// Replace pandoc's MathJax spans with static SVG produced by MathJax (TeX -> SVG).
// usage: node math2svg.cjs in.html out.html
// WeasyPrint has no maths engine, so every formula is turned into vector SVG here.
const fs = require('fs');
const path = require('path');
const req = require('module').createRequire(path.join(__dirname, '..', 'tools', 'node', 'package.json'));

const { mathjax } = req('mathjax-full/js/mathjax.js');
const { TeX } = req('mathjax-full/js/input/tex.js');
const { SVG } = req('mathjax-full/js/output/svg.js');
const { liteAdaptor } = req('mathjax-full/js/adaptors/liteAdaptor.js');
const { RegisterHTMLHandler } = req('mathjax-full/js/handlers/html.js');
const { AllPackages } = req('mathjax-full/js/input/tex/AllPackages.js');

const [, , inFile, outFile] = process.argv;
const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const tex = new TeX({ packages: AllPackages.filter(p => p !== 'bussproofs') });
const svg = new SVG({ fontCache: 'none' });
const doc = mathjax.document('', { InputJax: tex, OutputJax: svg });

function unescape(s) {
  return s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"')
          .replace(/&#39;/g, "'").replace(/&amp;/g, '&');
}

const cache = new Map();
let errors = 0, count = 0;
// MathJax 3 crashes on a bare rupee sign in maths mode; wrap it as text (outside \text{...} groups).
function fixRupee(t) {
  return t.split(/(\\(?:text|mathrm)\{[^{}]*\})/).map(
    (part, i) => (i % 2 ? part : part.replace(/₹/g, '\\text{₹}'))).join('');
}

function render(t, display) {
  t = fixRupee(t);
  const key = (display ? 'D:' : 'I:') + t;
  if (cache.has(key)) return cache.get(key);
  let node;
  try {
    node = doc.convert(t, { display, em: 16, ex: 8, containerWidth: 640 });
  } catch (e) {
    console.error('MathJax crashed on: ' + JSON.stringify(t) + ' :: ' + e.message);
    errors++;
    node = doc.convert('\\text{[maths error]}', { display, em: 16, ex: 8 });
  }
  let out = adaptor.outerHTML(adaptor.firstChild(node));  // the <svg> inside <mjx-container>
  if (out.includes('data-mml-node="merror"')) {
    errors++;
    console.error('TeX error in: ' + t);
  }
  // keep the SVG self-contained and accessible
  out = out.replace('<svg ', '<svg class="mj" aria-label="' +
                    t.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;') + '" ');
  cache.set(key, out);
  return out;
}

let html = fs.readFileSync(inFile, 'utf8');
html = html.replace(/<span class="math (inline|display)">\\[\(\[]([\s\S]*?)\\[\)\]]<\/span>/g,
  (m, kind, body) => {
    count++;
    return '<span class="math ' + kind + '">' + render(unescape(body).trim(), kind === 'display') + '</span>';
  });
fs.writeFileSync(outFile, html);
console.log(`math: ${count} formulas, ${cache.size} unique, ${errors} errors`);
if (errors) process.exit(2);
