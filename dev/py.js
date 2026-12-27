// Runs a Python script for the npm commands. Python is called python3 on Mac and Linux but usually just python on Windows, so this tries both.
const { spawnSync } = require('child_process');
for (const py of process.platform === 'win32' ? ['python', 'python3'] : ['python3', 'python']) {
  const r = spawnSync(py, process.argv.slice(2), { stdio: 'inherit' });
  if (r.error && r.error.code === 'ENOENT') continue;
  if (r.error) console.error(r.error.message);
  process.exit(r.status ?? 1);
}
console.error('Python not found. Install it from https://www.python.org/downloads/');
process.exit(1);
