// Render the Gấu Kairo 3D test scene frame-by-frame with headless Chromium, then encode with ffmpeg.
// Usage: node scripts/render_bear_3d.mjs <framesDir> [url]
//   (serve ytb-tools/public/kairo-stickman/3d on http://localhost:8765 first)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

// playwright is not a dependency of ytb-tools itself; reuse the copy installed for the Flow MCP server
async function loadPlaywright() {
  try { return await import('playwright'); } catch {}
  const here = path.dirname(fileURLToPath(import.meta.url));
  const alt = path.join(here, '..', 'mcp-servers', 'Google-Flow_MCP', 'node_modules', 'playwright', 'index.mjs');
  return import(pathToFileURL(alt).href);
}
const { chromium } = await loadPlaywright();

const outDir = process.argv[2];
const url = process.argv[3] || 'http://localhost:8765/render.html';
if (!outDir) { console.error('usage: node render_bear_3d.mjs <framesDir> [url]'); process.exit(1); }
fs.mkdirSync(outDir, { recursive: true });

// use whichever Playwright headless shell is already downloaded (avoids a fresh browser download)
function findHeadless() {
  if (process.env.CHROME_PATH) return process.env.CHROME_PATH;
  const cache = path.join(process.env.HOME, 'Library', 'Caches', 'ms-playwright');
  if (!fs.existsSync(cache)) return undefined;
  const dirs = fs.readdirSync(cache).filter((d) => d.startsWith('chromium_headless_shell-')).sort().reverse();
  for (const d of dirs) {
    const p = path.join(cache, d, 'chrome-headless-shell-mac-arm64', 'chrome-headless-shell');
    if (fs.existsSync(p)) return p;
  }
  return undefined;
}
const browser = await chromium.launch({ executablePath: findHeadless(), args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
page.on('console', (m) => { if (m.type() === 'error') console.error('[page]', m.text()); });
await page.goto(url);
await page.waitForFunction(() => window.renderReady === true, null, { timeout: 60000 });
const info = await page.evaluate(() => window.RENDER_INFO);
console.log('frames:', info.frames, `${info.W}x${info.H}@${info.FPS}`);
const t0 = Date.now();
for (let i = 0; i < info.frames; i++) {
  const dataUrl = await page.evaluate((n) => window.renderFrame(n), i);
  fs.writeFileSync(path.join(outDir, `f_${String(i).padStart(4, '0')}.jpg`), Buffer.from(dataUrl.split(',')[1], 'base64'));
  if (i % 30 === 0) console.log(`frame ${i}/${info.frames}  ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}
await browser.close();
console.log('done in', ((Date.now() - t0) / 1000).toFixed(1), 's');
