// Gate 1A/1B/1C Automated Zero-Defect 3D Audit + Gate 2A Contact Sheets + Gate 2B Full-Res 1:1 Hero Macro Exports
// Usage: node scripts/audit_3d_scene.mjs <outQaDir> <url>
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

async function loadPlaywright() {
  try { return await import('playwright'); } catch {}
  const here = path.dirname(fileURLToPath(import.meta.url));
  const alt = path.join(here, '..', 'mcp-servers', 'Google-Flow_MCP', 'node_modules', 'playwright', 'index.mjs');
  return import(pathToFileURL(alt).href);
}
const { chromium } = await loadPlaywright();

const outDir = process.argv[2];
const url = process.argv[3];
if (!outDir || !url) { console.error('usage: node audit_3d_scene.mjs <outQaDir> <url>'); process.exit(1); }
fs.mkdirSync(outDir, { recursive: true });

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

const browser = await chromium.launch({
  executablePath: findHeadless(),
  args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'],
});
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
const pageErrors = [];
page.on('console', (m) => { if (m.type() === 'error') { pageErrors.push(m.text()); console.error('[page]', m.text()); } });
page.on('pageerror', (e) => { pageErrors.push(String(e)); console.error('[pageerror]', e); });

await page.goto(url);
await page.waitForFunction(() => window.renderReady === true, null, { timeout: 60000 });
const info = await page.evaluate(() => window.RENDER_INFO);
console.log(`Loaded ${url}: ${info.frames} frames (${(info.frames / info.FPS).toFixed(2)}s), ${info.shots.length} shots`);

const sampleFrames = [];
const macroFrames = [];
for (const sh of info.shots) {
  const f1 = Math.min(info.frames - 1, Math.round((sh.start + (sh.end - sh.start) * 0.25) * info.FPS));
  const f2 = Math.min(info.frames - 1, Math.round((sh.start + (sh.end - sh.start) * 0.78) * info.FPS));
  sampleFrames.push({ f: f1, label: `${sh.name} A (${(f1 / info.FPS).toFixed(2)}s)` });
  if (f2 > f1 + 2) sampleFrames.push({ f: f2, label: `${sh.name} B (${(f2 / info.FPS).toFixed(2)}s)` });
  if (sh.heroMacro) macroFrames.push({ f: f2, name: sh.heroMacro });
}
sampleFrames.sort((a, b) => a.f - b.f);

const result = await page.evaluate(({ samples, macros }) => {
  const info = window.RENDER_INFO;
  const sampleIdxByFrame = new Map();
  samples.forEach((s, idx) => sampleIdxByFrame.set(s.f, idx));
  const macroByFrame = new Map();
  macros.forEach((m) => macroByFrame.set(m.f, m.name));

  const tw = 640, th = 360, cols = 3, perSheet = 18;
  const numSheets = Math.ceil(samples.length / perSheet);
  const sheets = Array.from({ length: numSheets }, (_, si) => {
    const count = Math.min(perSheet, samples.length - si * perSheet);
    const cv = document.createElement('canvas'); cv.width = cols * tw; cv.height = Math.ceil(count / cols) * th;
    const g = cv.getContext('2d'); g.fillStyle = '#111'; g.fillRect(0, 0, cv.width, cv.height);
    return { cv, g };
  });

  const violations = [];
  const macroUrls = [];
  for (let f = 0; f < info.frames; f++) {
    const wantSample = sampleIdxByFrame.has(f);
    const wantMacro = macroByFrame.has(f);
    const wantAudit = (f % 2 === 0);
    if (!wantSample && !wantMacro && !wantAudit) continue;
    if (wantSample || wantMacro) window.renderFrame(f);
    const res = window.auditFrame(f);
    if (wantAudit && res.issues.length > 0) violations.push(res);
    if (wantSample) {
      const idx = sampleIdxByFrame.get(f);
      const si = Math.floor(idx / perSheet), li = idx % perSheet;
      const { g } = sheets[si];
      const x = (li % cols) * tw, y = Math.floor(li / cols) * th;
      g.drawImage(window.__dbg.out, x, y, tw, th);
      const lbl = samples[idx].label;
      g.fillStyle = 'rgba(0,0,0,0.75)'; g.fillRect(x + 6, y + 6, Math.min(tw - 12, lbl.length * 13 + 22), 30);
      g.fillStyle = '#ffe05c'; g.font = 'bold 20px Arial'; g.fillText(lbl, x + 14, y + 27);
    }
    if (wantMacro) {
      // Gate 2B: Full-resolution 1920x1080 1:1 inspection frame!
      macroUrls.push({ name: macroByFrame.get(f), url: window.__dbg.out.toDataURL('image/jpeg', 0.94) });
    }
  }
  return { violations, dataUrls: sheets.map((s) => s.cv.toDataURL('image/jpeg', 0.90)), macroUrls };
}, { samples: sampleFrames, macros: macroFrames });

console.log(`GATE 1A/1B/1C AUDIT: checked ${Math.ceil(info.frames / 2)} frames -> ${result.violations.length} violations`);
for (const v of result.violations.slice(0, 25)) {
  console.log(`  [!] f=${v.frame} t=${v.t}s shot=${v.shot}: ${v.issues.join(' | ')}`);
}
for (let i = 0; i < result.dataUrls.length; i++) {
  const p = path.join(outDir, `qa_sheet_${i + 1}.jpg`);
  fs.writeFileSync(p, Buffer.from(result.dataUrls[i].split(',')[1], 'base64'));
  console.log(`Wrote QA sheet: ${p}`);
}
for (const m of result.macroUrls) {
  const p = path.join(outDir, `${m.name}.jpg`);
  fs.writeFileSync(p, Buffer.from(m.url.split(',')[1], 'base64'));
  console.log(`Wrote 1:1 FULL-RES MACRO: ${p}`);
}

await browser.close();
if (pageErrors.length > 0 || result.violations.length > 0) {
  console.error(`AUDIT FAILED: pageErrors=${pageErrors.length}, violations=${result.violations.length}`);
  process.exit(2);
}
console.log('ALL GATE 1A/1B/1C & GATE 2A/2B CHECKS PASSED WITH 0 VIOLATIONS!');
