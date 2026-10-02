// Build the review page for a LaTeX file:  node build.mjs [path/to/file.tex]
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { createRequire } from 'module';
import { convertTex } from './tex2html.mjs';

const DIR = path.dirname(new URL(import.meta.url).pathname);
const TEX = path.resolve(process.argv[2] || path.join(DIR, '..', 'dr_geodesics.tex'));
const require = createRequire(import.meta.url);
const KATEX_DIST = path.dirname(require.resolve('katex/dist/katex.min.css'));
const rd = (f) => fs.readFileSync(path.join(DIR, f), 'utf8');

const r = convertTex(TEX);
if (r.problems.length) console.warn('conversion problems:', [...new Set(r.problems)]);
const hash = crypto.createHash('sha1').update(fs.readFileSync(TEX)).digest('hex').slice(0, 7);
const date = new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
const BUILD = {
  file: path.relative(path.join(DIR, '..', '..', '..'), TEX), hash, date,
  macros: { '\\R': '\\mathbb R', '\\T': '\\mathbb T', '\\one': '\\mathbf 1', '\\dx': '\\Delta x', '\\Kset': '\\mathcal K', '\\prox': '\\operatorname{prox}', '\\ip': '\\langle #1,#2\\rangle' },
};

let katexCss = fs.readFileSync(path.join(KATEX_DIST, 'katex.min.css'), 'utf8');
katexCss = katexCss.replace(/src:url\(fonts\/(KaTeX_[A-Za-z0-9-]+)\.woff2\) format\("woff2"\),url\(fonts\/\1\.woff\) format\("woff"\),url\(fonts\/\1\.ttf\) format\("truetype"\)/g,
  (_, name) => `src:url(data:font/woff2;base64,${fs.readFileSync(path.join(KATEX_DIST, 'fonts', name + '.woff2')).toString('base64')}) format("woff2")`);
if (/url\(fonts\//.test(katexCss)) throw new Error('KaTeX font not inlined');

const fill = {
  '/*KATEX_CSS*/': katexCss,
  '/*PAGE_CSS*/': rd('style.css'),
  '<!--DOC-->': r.html,
  '/*BUILD*/': 'const BUILD = ' + JSON.stringify(BUILD).replace(/</g, '\\u003c') + ';',
  '/*APP_JS*/': rd('app.js'),
};
let page = rd('template.html');
for (const [k, v] of Object.entries(fill)) {
  if (page.split(k).length !== 2) throw new Error('placeholder ' + k);
  page = page.split(k).join(v);
}
const out = path.join(DIR, 'note-review.html');
fs.writeFileSync(out, page);
fs.writeFileSync(path.join(DIR, 'blocks.json'), JSON.stringify({ build: BUILD, blocks: r.blocks }, null, 0));
console.log(`blocks ${r.blocks.length}, version ${hash}, ${(page.length / 1024).toFixed(0)} KiB -> ${out}`);
