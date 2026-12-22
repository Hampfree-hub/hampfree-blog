const fs = require('fs');
const path = require('path');

const base = 'D:\\Projects\\Github-crypto\\felag\\src\\content';

function extractFM(text) {
  const firstDash = text.indexOf('---');
  if (firstDash < 0) return null;
  let afterFirst = text.indexOf('\n', firstDash + 3);
  if (afterFirst < 0) return null;
  const afterFirstLine = text.indexOf('---', afterFirst + 1);
  if (afterFirstLine < 0) return null;
  const fmText = text.substring(firstDash + 3, afterFirstLine).trim();
  const result = {};
  const lines = fmText.split('\n');
  for (const line of lines) {
    const colonIdx = line.indexOf(':');
    if (colonIdx < 0) continue;
    const key = line.substring(0, colonIdx).trim();
    let val = line.substring(colonIdx + 1).trim();
    val = val.replace(/\\"/g, '"').replace(/^["']/, '').replace(/["']$/, '');
    result[key] = val;
  }
  return result;
}

function scanDir(dir, lang) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      scanDir(fullPath, lang);
      continue;
    }
    if (entry.name !== 'index.md') continue;
    let text;
    try { text = fs.readFileSync(fullPath, 'utf-8'); } catch { continue; }
    const fm = extractFM(text);
    if (!fm || fm.category !== 'compass') continue;
    const rel = path.relative(base, fullPath);
    console.log((fm.draft === 'true' ? '[DRAFT]' : '[PUB]  ') + ' ' + (fm.title || 'NO TITLE') + ' | ' + rel);
  }
}

for (const lang of ['blog-ru', 'blog-en']) {
  const lp = path.join(base, lang);
  if (fs.existsSync(lp)) scanDir(lp, lang);
}
