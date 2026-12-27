#!/usr/bin/env python3
"""Build the published page from the readable source.

    python3 build.py SOURCE.html OUT.html

Minifies every inline <script> (the 3D scene as a module, the menu script as a plain script) and every <style> block with esbuild,
drops HTML comments, and trims the indentation and blank lines between tags. The importmap and external scripts are left as they are.
Everything else — text, attributes, the order of the page — stays the same, so the built page behaves exactly like the source.
Needs esbuild: run  npm install  in the repository root (or have esbuild on the PATH).
"""
import os, re, subprocess, sys, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = 'esbuild.cmd' if os.name == 'nt' else 'esbuild'   # npm also puts a plain 'esbuild' there on Windows, but it's a shell script Windows can't run
ESB = next((p for p in (os.path.join(HERE, 'node_modules', '.bin', EXE), os.path.join(HERE, '..', 'node_modules', '.bin', EXE)) if os.path.exists(p)), None)
if not ESB:
    ESB = shutil.which('esbuild') or sys.exit('esbuild not found: run  npm install  in the repository root')

def esbuild(code, *args):
    r = subprocess.run([ESB, '--minify', '--legal-comments=none', *args], input=code.encode(), capture_output=True)
    if r.returncode:
        sys.exit(r.stderr.decode())
    return r.stdout.decode().strip()

def main(src, out):
    html = open(src, encoding='utf-8').read()

    def script(m):
        attrs, body = m.group(1), m.group(2)
        if 'src=' in attrs or 'importmap' in attrs or not body.strip():
            return m.group(0)
        if 'type="module"' in attrs:
            return '<script type="module">' + esbuild(body, '--format=esm', '--target=es2020', '--loader=js') + '</script>'
        return '<script>' + esbuild(body, '--target=es2020', '--loader=js') + '</script>'

    def style(m):
        return '<style>' + esbuild(m.group(1), '--loader=css') + '</style>'

    # pull scripts and styles out first so the HTML trimming below never touches code
    keep = []
    def stash(s):
        keep.append(s)
        return f'\x00{len(keep) - 1}\x00'
    html = re.sub(r'<script([^>]*)>(.*?)</script>', lambda m: stash(script(m)), html, flags=re.S)
    html = re.sub(r'<style>(.*?)</style>', lambda m: stash(style(m)), html, flags=re.S)
    html = re.sub(r'<!--(?!\[).*?-->', '', html, flags=re.S)          # HTML comments
    html = re.sub(r'\n\s*', '\n', html).strip()                       # indentation and blank lines
    html = re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], html)
    open(out, 'w', encoding='utf-8', newline='\n').write(html + '\n')
    a, b = os.path.getsize(src), os.path.getsize(out)
    print(f'{src}: {a:,} bytes -> {out}: {b:,} bytes ({100 * (a - b) / a:.0f}% smaller)')

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
