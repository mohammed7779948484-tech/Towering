#!/usr/bin/env node
// Import SVG designs into a LOCAL self-hosted Penpot and export a .penpot file.
// Penpot itself converts each SVG into editable shapes (the same path as Shift+K "Import image").
//
//   node design/_penpot/penpot-import.mjs --name "Towering samples" --out design/_penpot/towering-samples.penpot a.svg b.svg ...
//
// Needs: Penpot running at http://localhost:9001 (see toolkit/penpot.md) and a local account whose
// email/password are in a file outside Git (default /home/user/thirdparty/penpot/local-account.txt,
// lines "email=..." and "password=..."). Run from the workspace root.

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FALLBACK_BROWSERS = process.env.TOWERING_PW_BROWSERS || '/home/user/thirdparty/ms-playwright';
if (fs.existsSync(FALLBACK_BROWSERS)) process.env.PLAYWRIGHT_BROWSERS_PATH = FALLBACK_BROWSERS;
const { chromium } = await import(path.resolve(HERE, '../_render/node_modules/playwright/index.mjs'));

const argv = process.argv.slice(2);
let name = 'Towering designs', out = 'design/_penpot/towering.penpot', base = 'http://localhost:9001';
let accountFile = '/home/user/thirdparty/penpot/local-account.txt', shots = null;
const files = [];
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a === '--name') name = argv[++i];
  else if (a === '--out') out = argv[++i];
  else if (a === '--base') base = argv[++i];
  else if (a === '--account') accountFile = argv[++i];
  else if (a === '--shots') shots = argv[++i];
  else files.push(path.resolve(a));
}
if (!files.length) { console.error('usage: penpot-import.mjs [--name N] [--out file.penpot] a.svg b.svg ...'); process.exit(1); }
const acct = Object.fromEntries(fs.readFileSync(accountFile, 'utf8').trim().split('\n').map((l) => [l.slice(0, l.indexOf('=')), l.slice(l.indexOf('=') + 1)]));

const browser = await chromium.launch({ args: ['--no-proxy-server'] });
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 }, acceptDownloads: true });
const page = await ctx.newPage();
const shot = async (n) => { if (shots) { fs.mkdirSync(shots, { recursive: true }); await page.screenshot({ path: path.join(shots, n) }); } };

// RPC helper: JSON in/out, cookie session shared with the page.
const rpc = async (method, params) => {
  const r = await ctx.request.post(`${base}/api/main/methods/${method}`, {
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, data: params,
  });
  if (!r.ok()) throw new Error(`${method}: ${r.status()} ${(await r.text()).slice(0, 300)}`);
  const ct = r.headers()['content-type'] || '';
  return ct.includes('json') ? r.json() : r.body();
};

try {
  const profile = await rpc('login-with-password', { email: acct.email, password: acct.password });
  const file = await rpc('create-file', { name, projectId: profile.defaultProjectId });
  const full = await rpc('get-file', { id: file.id });
  const pageId = (full.data?.pages || [])[0];
  console.log(`file ${file.id} page ${pageId}`);

  await page.goto(`${base}/#/workspace?team-id=${profile.defaultTeamId}&file-id=${file.id}&page-id=${pageId}`);
  await page.waitForSelector('input[type=file]', { state: 'attached', timeout: 60000 });
  await page.waitForTimeout(3000);
  await shot('01-workspace.png');

  // One page per design: Penpot drops an import into whatever board is under the viewport centre,
  // so a fresh page per SVG keeps them apart. Each import is sized back to the SVG's own px size,
  // moved to 0,0 and wrapped in a board (Ctrl+Alt+G) so it exports at exactly that size.
  for (const [i, f] of files.entries()) {
    if (i > 0) {
      // the "+" icon button in the Pages title bar of the layers sidebar
      const add = page.locator('[class*="title_bar"]', { has: page.locator('button', { hasText: /^Pages$/i }) }).locator('button[class*="icon_button"]').first();
      await add.click();
      await page.waitForTimeout(2000);
      await page.keyboard.press('Escape'); // leave the page-name editor
      await page.getByText(`Page ${i + 1}`, { exact: true }).first().click();
      await page.waitForTimeout(2500);
    }
    const svgHead = fs.readFileSync(f, 'utf8').slice(0, 2000); // nominal px size, for the log
    const W = Number((/<svg[^>]*\swidth="([\d.]+)/.exec(svgHead) || [])[1]) || null;
    const H = Number((/<svg[^>]*\sheight="([\d.]+)/.exec(svgHead) || [])[1]) || null;
    const importPath = f;
    const input = page.locator('input[type=file][accept*="svg"], input[type=file][accept*="image"]').first();
    await input.setInputFiles(importPath);
    await page.waitForTimeout(6000);
    try {
      const size = page.locator('[class*="measures__size"] input');
      const pos = page.locator('[class*="measures__position"] input');
      const set = async (loc, idx, v) => { const el = loc.nth(idx); await el.focus(); await el.fill(String(v)); await el.press('Tab'); await page.waitForTimeout(700); };
      const before = await Promise.all([size.nth(0), size.nth(1)].map((l) => l.inputValue()));
      console.log(`  imported as ${before.join('x')}`);
      // Wrap in a board (Ctrl+Alt+G) at the size Penpot imported it, then move the board to 0,0.
      // Penpot 2.18 does not import SVG at 1:1 (seen 0.9x for the story and square, 0.75x for the
      // feed card). Scripted resizing with scale-content (K) did not take, so the board keeps the
      // imported size; see toolkit/penpot.md for the two-click fix inside Penpot.
      await page.keyboard.press('Control+Alt+KeyG');
      await page.waitForTimeout(1500);
      await set(pos, 0, 0); await set(pos, 1, 0);
      const got = await Promise.all([size.nth(0), size.nth(1), pos.nth(0), pos.nth(1)].map((l) => l.inputValue()));
      console.log(`  board W,H,X,Y = ${got.join(',')}`);
      await page.keyboard.press('Escape');
    } catch (e) { console.warn(`  ! could not size/place ${path.basename(f)}: ${String(e).split('\n')[0]}`); }
    console.log(`imported ${path.basename(f)}${W ? ` (${W}x${H})` : ''} on page ${i + 1}`);
    await page.keyboard.press('Shift+Digit1');
    await page.waitForTimeout(1500);
    await shot(`page-${i + 1}.png`);
  }
  await page.waitForTimeout(3000);
  await page.keyboard.press('Shift+Digit1'); // zoom to fit all
  await page.waitForTimeout(3000);
  await shot('02-imported.png');

  const stats = await rpc('get-file-stats', { id: file.id }).catch((e) => ({ error: String(e) }));
  console.log('stats', JSON.stringify(stats).slice(0, 400));

  const bin = await rpc('export-binfile', { fileId: file.id, includeLibraries: false, embedAssets: true });
  // Penpot 2.x answers export-binfile as a server-sent-event stream of progress events;
  // the last event ("end") carries the URI of the finished .penpot file.
  const text = Buffer.isBuffer(bin) ? bin.toString('utf8') : JSON.stringify(bin);
  const m = /event: end\s*\ndata: (\{.*\})/.exec(text);
  if (!m) throw new Error(`export-binfile: no end event: ${text.slice(-300)}`);
  const uri = JSON.parse(m[1])['~#uri'] || JSON.parse(m[1]).uri;
  const dl = await ctx.request.get(uri);
  if (!dl.ok()) throw new Error(`download ${uri}: ${dl.status()}`);
  const buf = await dl.body();
  fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
  fs.writeFileSync(out, buf);
  console.log(`wrote ${out} (${buf.length} bytes)`);
} finally {
  await browser.close();
}
