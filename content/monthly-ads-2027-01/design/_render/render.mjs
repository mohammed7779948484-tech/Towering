#!/usr/bin/env node
// Towering ad renderer: HTML/CSS or SVG (Arabic RTL) -> PNG with Playwright Chromium.
//
// Run from the workspace root (content/monthly-ads-2027-01/):
//   node design/_render/render.mjs <input.html|.svg> <output.png> <width> <height> [options]
//   node design/_render/render.mjs --batch <dir> [--out <dir>] [--size WxH] [options]
//
// Options:
//   --data <file.json>  fill {{key}} placeholders in the input (single mode).
//                       In batch mode a <name>.json beside <name>.html is used automatically.
//   --scale <n>         device scale factor (default 1: a 1080x1920 page gives a 1080x1920 PNG)
//   --guides            also write <output>-guides.png with platform safe zones drawn on top
//   --strict            exit 1 if any text overflows its box or the canvas
//   --pdf               also write <output>.pdf (vector, same size; for print or Penpot/Illustrator)
//   --svg               also write <output>.svg (vector, text outlined as glyph paths; needs pdftocairo)
//
// Every page gets two stylesheets injected: the IBM Plex Sans Arabic @font-face rules
// (absolute paths to design/fonts/) and design/_render/templates/brand.css (tokens + base).
// Built-in placeholders: {{BRAND}} (design/brand/ folder URL) and {{TEMPLATES}} (templates folder URL).
// Elements with a data-fit attribute have their font-size shrunk until they no longer overflow.
// Batch mode: a <meta name="render-size" content="1080x1920,1080x1350"> in a page sets its sizes;
// files whose name starts with "_" are skipped.

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { execFileSync } from 'node:child_process';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FONTS_DIR = path.resolve(HERE, '..', 'fonts');
const BRAND_CSS = path.join(HERE, 'templates', 'brand.css');

// Browser location: the environment may point PLAYWRIGHT_BROWSERS_PATH at an empty folder.
// Fall back to the copy that setup.sh makes, if it exists.
const FALLBACK_BROWSERS = process.env.TOWERING_PW_BROWSERS || '/home/user/thirdparty/ms-playwright';
function browsersPresent(p) {
  try { return fs.readdirSync(p).some((d) => d.startsWith('chromium')); } catch { return false; }
}
if (!browsersPresent(process.env.PLAYWRIGHT_BROWSERS_PATH || '') && browsersPresent(FALLBACK_BROWSERS)) {
  process.env.PLAYWRIGHT_BROWSERS_PATH = FALLBACK_BROWSERS;
}
const { chromium } = await import('playwright');

// ---------- args ----------
const argv = process.argv.slice(2);
const opts = { scale: 1, guides: false, strict: false };
const pos = [];
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a === '--batch') opts.batch = argv[++i];
  else if (a === '--out') opts.out = argv[++i];
  else if (a === '--size') opts.size = argv[++i];
  else if (a === '--data') opts.data = argv[++i];
  else if (a === '--scale') opts.scale = Number(argv[++i]);
  else if (a === '--guides') opts.guides = true;
  else if (a === '--strict') opts.strict = true;
  else if (a === '--pdf') opts.pdf = true;
  else if (a === '--svg') opts.svg = true;
  else if (a === '-h' || a === '--help') { usage(0); }
  else pos.push(a);
}
function usage(code) {
  console.log(fs.readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').filter((l) => l.startsWith('//')).map((l) => l.slice(3)).join('\n'));
  process.exit(code);
}

// ---------- injected CSS ----------
const WEIGHTS = { Regular: 400, Medium: 500, SemiBold: 600, Bold: 700 };
const fontFaceCss = Object.entries(WEIGHTS).map(([name, w]) => {
  const f = path.join(FONTS_DIR, `IBMPlexSansArabic-${name}.ttf`);
  if (!fs.existsSync(f)) return '';
  return `@font-face{font-family:"IBM Plex Sans Arabic";font-weight:${w};font-style:normal;font-display:block;src:url("${pathToFileURL(f).href}") format("truetype");}`;
}).join('\n');
const brandCss = fs.existsSync(BRAND_CSS) ? fs.readFileSync(BRAND_CSS, 'utf8') : '';

// ---------- safe zones (px on a 1080-wide canvas), see toolkit/design-system.md ----------
const SAFE = {
  '1080x1920': { top: 220, bottom: 420, left: 60, right: 150, note: 'TikTok/Reels/Snap/Stories UI' },
  '1080x1350': { top: 60, bottom: 60, left: 60, right: 60, note: 'feed 4:5 margin' },
  '1080x1080': { top: 60, bottom: 60, left: 60, right: 60, note: 'square margin' },
};

// Built-in placeholders, usable from any folder: {{BRAND}} = design/brand, {{TEMPLATES}} = design/_render/templates
const BUILTINS = {
  BRAND: pathToFileURL(path.resolve(HERE, '..', 'brand')).href,
  TEMPLATES: pathToFileURL(path.join(HERE, 'templates')).href,
};
function fillTemplate(src, data) {
  data = { ...BUILTINS, ...(data || {}) };
  return src.replace(/\{\{\s*([\w.-]+)\s*\}\}/g, (m, k) => {
    const v = k.split('.').reduce((o, p) => (o == null ? o : o[p]), data);
    return v == null ? m : String(v);
  });
}

function svgToHtml(svg) {
  return `<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:transparent}svg{display:block;width:100vw;height:100vh}</style></head><body>${svg}</body></html>`;
}

// Writes the prepared page beside the input so relative URLs (images, css) still resolve.
function preparePage(input, data) {
  let src = fs.readFileSync(input, 'utf8');
  if (input.toLowerCase().endsWith('.svg')) src = svgToHtml(src);
  src = fillTemplate(src, data);
  const left = [...src.matchAll(/\{\{\s*([\w.-]+)\s*\}\}/g)].map((m) => m[1]);
  if (left.length) console.warn(`  ! unfilled placeholders in ${path.basename(input)}: ${[...new Set(left)].join(', ')}`);
  const tmp = path.join(path.dirname(input), `.render-${process.pid}-${path.basename(input)}.html`);
  fs.writeFileSync(tmp, src);
  return tmp;
}

async function renderOne(browser, input, output, width, height, data) {
  const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: opts.scale, locale: 'ar-SA' });
  const page = await ctx.newPage();
  const tmp = preparePage(input, data);
  let problems = [];
  try {
    await page.goto(pathToFileURL(tmp).href, { waitUntil: 'load' });
    await page.addStyleTag({ content: fontFaceCss + '\n' + brandCss });
    // Make sure every weight is really loaded before shooting (no fallback-font frames).
    const fontState = await page.evaluate(async (weights) => {
      await Promise.all(weights.map((w) => document.fonts.load(`${w} 40px "IBM Plex Sans Arabic"`, 'تاورينج')));
      await document.fonts.ready;
      return weights.map((w) => [w, document.fonts.check(`${w} 40px "IBM Plex Sans Arabic"`, 'تاورينج')]);
    }, Object.values(WEIGHTS));
    const missing = fontState.filter(([, ok]) => !ok).map(([w]) => w);
    if (missing.length) problems.push(`font weights not loaded: ${missing.join(',')}`);
    // Wait for images.
    await page.evaluate(() => Promise.all([...document.images].map((im) => im.complete ? 0 : new Promise((r) => { im.onload = im.onerror = r; }))));
    // Auto-fit text marked data-fit: shrink font-size until the text fits the element's width
    // and its max-height (or data-fit-height="px"). Line boxes are measured, not glyph ink,
    // because Arabic ascenders/descenders of IBM Plex reach past a tight line-height.
    await page.evaluate(() => {
      for (const el of document.querySelectorAll('[data-fit]')) {
        const min = Number(el.dataset.fitMin || 0.5);
        const cs = getComputedStyle(el);
        const limit = Number(el.dataset.fitHeight) || parseFloat(cs.maxHeight) || Infinity;
        const base = parseFloat(cs.fontSize);
        const saved = el.style.maxHeight;
        el.style.maxHeight = 'none';
        let s = 1;
        const tooBig = () => el.offsetHeight > limit + 1 || el.scrollWidth > el.clientWidth + 1;
        while (tooBig() && s > min) { s -= 0.02; el.style.fontSize = `${base * s}px`; }
        el.style.maxHeight = saved;
        if (s < 1) el.dataset.fitScale = s.toFixed(2);
      }
    });
    // Overflow / clipping check.
    const found = await page.evaluate(({ W, H }) => {
      const out = [];
      const all = document.body.querySelectorAll('*');
      for (const el of all) {
        if (el.closest('[data-allow-bleed]')) continue;
        const hasText = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
        if (!hasText) continue;
        const r = el.getBoundingClientRect();
        const name = el.className ? `.${String(el.className).split(' ')[0]}` : el.tagName.toLowerCase();
        if (r.width && (r.left < -1 || r.top < -1 || r.right > W + 1 || r.bottom > H + 1)) out.push(`${name} outside canvas`);
        if (el.scrollWidth > el.clientWidth + 2 || el.scrollHeight > el.clientHeight + 2) {
          const cs = getComputedStyle(el);
          if (cs.overflow !== 'visible' || cs.overflowX !== 'visible' || cs.overflowY !== 'visible') out.push(`${name} text clipped`);
        }
      }
      return out;
    }, { W: width, H: height });
    problems.push(...found);
    fs.mkdirSync(path.dirname(path.resolve(output)), { recursive: true });
    await page.screenshot({ path: output, type: 'png', fullPage: false, animations: 'disabled' });
    if (opts.pdf || opts.svg) {
      const pdfPath = output.replace(/\.png$/i, '') + '.pdf';
      await page.emulateMedia({ media: 'screen' });
      await page.pdf({ path: pdfPath, width: `${width}px`, height: `${height}px`, printBackground: true, pageRanges: '1' });
      if (opts.svg) {
        const svgPath = output.replace(/\.png$/i, '') + '.svg';
        try {
          execFileSync('pdftocairo', ['-svg', pdfPath, svgPath]);
          // pdftocairo writes points (0.75 px); restate the outer size in px, viewBox unchanged.
          const svg = fs.readFileSync(svgPath, 'utf8').replace(/<svg([^>]*?) width="[\d.]+(pt)?" height="[\d.]+(pt)?"/, `<svg$1 width="${width}" height="${height}"`);
          fs.writeFileSync(svgPath, svg);
        }
        catch (e) { problems.push(`svg export failed (${e.message.split('\n')[0]})`); }
        if (!opts.pdf) fs.rmSync(pdfPath, { force: true });
      }
    }
    if (opts.guides) {
      const z = SAFE[`${width}x${height}`];
      if (z) {
        await page.evaluate((z) => {
          const d = document.createElement('div');
          d.style.cssText = `position:fixed;inset:0;pointer-events:none;z-index:99999;`;
          d.innerHTML = `<div style="position:absolute;left:0;right:0;top:0;height:${z.top}px;background:rgba(255,0,80,.35)"></div>
            <div style="position:absolute;left:0;right:0;bottom:0;height:${z.bottom}px;background:rgba(255,0,80,.35)"></div>
            <div style="position:absolute;top:0;bottom:0;left:0;width:${z.left}px;background:rgba(255,0,80,.25)"></div>
            <div style="position:absolute;top:0;bottom:0;right:0;width:${z.right}px;background:rgba(255,0,80,.25)"></div>
            <div style="position:absolute;left:8px;bottom:8px;font:600 22px sans-serif;color:#fff;direction:ltr">${z.note}: keep text out of red</div>`;
          document.body.appendChild(d);
        }, z);
        await page.screenshot({ path: output.replace(/\.png$/i, '') + '-guides.png', type: 'png' });
      }
    }
  } finally {
    fs.rmSync(tmp, { force: true });
    await ctx.close();
  }
  const tag = problems.length ? `WARN ${problems.join('; ')}` : 'ok';
  console.log(`${path.relative(process.cwd(), output)}  ${width}x${height}  ${tag}`);
  return problems;
}

function parseSize(s) {
  const m = /^(\d+)x(\d+)$/.exec(String(s).trim());
  if (!m) throw new Error(`bad size "${s}", expected WxH`);
  return [Number(m[1]), Number(m[2])];
}

const browser = await chromium.launch();
let allProblems = 0;
try {
  if (opts.batch) {
    const dir = path.resolve(opts.batch);
    const outDir = path.resolve(opts.out || dir);
    const files = fs.readdirSync(dir).filter((f) => /\.(html|svg)$/i.test(f) && !f.startsWith('_') && !f.startsWith('.')).sort();
    if (!files.length) console.warn(`no .html/.svg files in ${dir}`);
    for (const f of files) {
      const input = path.join(dir, f);
      const base = f.replace(/\.(html|svg)$/i, '');
      const jsonPath = path.join(dir, `${base}.json`);
      const data = fs.existsSync(jsonPath) ? JSON.parse(fs.readFileSync(jsonPath, 'utf8')) : undefined;
      const src = fs.readFileSync(input, 'utf8');
      const meta = /<meta\s+name=["']render-size["']\s+content=["']([^"']+)["']/i.exec(src);
      const sizes = (meta ? meta[1] : (opts.size || '1080x1920')).split(',').map(parseSize);
      for (const [w, h] of sizes) {
        const name = sizes.length > 1 ? `${base}-${w}x${h}.png` : `${base}.png`;
        allProblems += (await renderOne(browser, input, path.join(outDir, name), w, h, data)).length;
      }
    }
  } else {
    if (pos.length < 4) usage(1);
    const [input, output, w, h] = pos;
    const data = opts.data ? JSON.parse(fs.readFileSync(opts.data, 'utf8')) : undefined;
    allProblems += (await renderOne(browser, path.resolve(input), path.resolve(output), Number(w), Number(h), data)).length;
  }
} finally {
  await browser.close();
}
if (opts.strict && allProblems) process.exit(1);
