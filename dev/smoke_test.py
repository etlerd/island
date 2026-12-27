#!/usr/bin/env python3
"""Load the page in a headless browser and fail if the live island doesn't come up. Run from the repository root with the server running:

    npm run serve          (in one terminal)
    npm run test-page      (in another)
    npm run smoke

Checks site/index.html (the built page, three.js from the CDN) and site/_test.html (from the source, local three.js), both at once.
Each must fade from the still image to the live 3D scene and load the gull model, with no page or console errors. The test page must also
have all four gulls; the built page has no hooks to count them with. A screenshot of each live scene lands in dev/out/.
Needs:  pip install playwright, and a browser: Chrome or Edge if installed, otherwise python3 -m playwright install chromium.
CHROME=path in the environment picks a particular browser.
Software WebGL (SwiftShader) is slow, so the scene runs at a few frames a second here; that's normal. It waits up to WAIT seconds and
moves on as soon as everything is there, or as soon as something breaks.
"""
import asyncio, os, sys, time
from playwright.async_api import async_playwright, Error
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
BASE = 'http://localhost:8765/site/'
WAIT = 100
GULLS = 4
STATE = "({live: !!document.querySelector('#app.live'), gulls: window.__GULLS ? __GULLS.length : null})"

async def check(b, page, q='', hooks=False):
    pg = await b.new_page(viewport={'width': 800, 'height': 500}); errs = []; glb = []; t = time.time(); s = {'live': False, 'gulls': None}
    # the page falls back to the still image when it runs under 14 frames a second, which software WebGL always does: turn that off
    await pg.add_init_script('window.__noAdapt=true')
    pg.on('pageerror', lambda e: errs.append(str(e)))
    # a missing file is reported by the response check below, with its name
    pg.on('console', lambda m: errs.append(m.text[:300]) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    pg.on('response', lambda r: errs.append(f'{r.status} {r.url}') if r.status >= 400 and not r.url.endswith('favicon.ico') else None)
    pg.on('requestfailed', lambda r: errs.append(f'{r.failure} {r.url}') if r.url.endswith(('.js', '.glb')) else None)
    pg.on('requestfinished', lambda r: glb.append(1) if r.url.endswith('seagull.glb') else None)
    waiting = set(); pg.on('request', lambda r: waiting.add(r.url.split('/')[-1])); [pg.on(k, lambda r: waiting.discard(r.url.split('/')[-1])) for k in ('requestfinished', 'requestfailed')]
    ready = lambda: s['live'] and glb and (not hooks or s['gulls'] == GULLS)
    try:
        await pg.goto(BASE + page + q, wait_until='commit')   # don't wait for the whole load here: the loop below has its own, longer limit
        while not errs and not ready() and time.time() - t < WAIT:
            await asyncio.sleep(.5); s = await pg.evaluate(STATE)
        if ready(): await asyncio.sleep(2)   # let the still image finish fading, and catch any late error
        os.makedirs('dev/out', exist_ok=True); await pg.screenshot(path=f'dev/out/{page}.png', timeout=60000)
    except Error as e:
        errs.append(str(e).split('\n')[0])
    bad = list(errs)
    if not s['live']: bad.append('the live scene never appeared')
    if not glb: bad.append('the gull model never loaded')
    if hooks and s['gulls'] != GULLS: bad.append(f"{s['gulls'] or 0} gulls instead of {GULLS}")
    print(f"{page}: {'FAILED: ' + '; '.join(bad) if bad else 'ok, live scene up' + (f', {GULLS} gulls' if hooks else ', gull model loaded')} ({time.time() - t:.0f} s)")
    if bad and waiting: print('   still loading:', ', '.join(sorted(waiting)))
    await pg.close(); return not bad

async def browser(p):
    if os.environ.get('CHROME'): return await p.chromium.launch(args=ARGS, executable_path=os.environ['CHROME'])
    for how in ({'channel': 'chrome'}, {'channel': 'msedge'}, {}):
        try: return await p.chromium.launch(args=ARGS, **how)
        except Error: pass
    sys.exit('No browser found. Install Chrome, or run: python3 -m playwright install chromium')

async def main():
    async with async_playwright() as p:
        b = await browser(p)
        ok = all(await asyncio.gather(check(b, 'index.html'), check(b, '_test.html', '?h=14&l=0', hooks=True)))
        await b.close(); print('OK' if ok else 'FAILED'); return ok

if __name__ == '__main__':
    sys.exit(0 if asyncio.run(main()) else 1)
