// Renders the-key.html into: one-page PDFs (AR, EN), email image slices, and preview screenshots.
// usage: NODE_PATH=<dir with playwright> node render.js [previewDir]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const dir = __dirname;
  const previews = process.argv[2] ? path.resolve(process.argv[2]) : null;
  const wrapped = path.join(dir, '_preview.html');
  fs.writeFileSync(wrapped,
    '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<style>body{margin:0;font:14px system-ui}img{max-width:100%}[hidden]{display:none!important}</style></head><body>' +
    fs.readFileSync(path.join(dir, 'the-key.html'), 'utf8') + '</body></html>');
  fs.mkdirSync(path.join(dir, 'email'), { recursive: true });
  const b = await chromium.launch();
  const errs = [];
  async function open(w, dpr, hash) {
    const c = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: dpr, colorScheme: 'light' });
    const p = await c.newPage();
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('pageerror', e => errs.push(String(e)));
    await p.goto('file://' + wrapped + hash);
    await p.waitForLoadState('networkidle');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    return p;
  }
  for (const L of ['ar', 'en']) {
    // PDF: one continuous page at the A4-width layout, so no section is split
    let p = await open(794, 1, '#' + L);
    const m = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, h: document.documentElement.scrollHeight }));
    console.log(L, 'pdf layout', JSON.stringify(m));
    await p.emulateMedia({ media: 'screen' });
    await p.addStyleTag({ content: '.top a{display:none!important}' });
    await p.pdf({ path: path.join(dir, `Suitiee-The-Key-No1-Nov2026-${L.toUpperCase()}.pdf`), width: '794px', height: (m.h + 1) + 'px', printBackground: true, pageRanges: '1', margin: { top: 0, bottom: 0, left: 0, right: 0 } });
    if (previews) await p.screenshot({ path: path.join(previews, `sum-${L}-a4.png`), fullPage: true });
    await p.context().close();
    // email slices: phone-width layout at high density, one image per section
    p = await open(430, 2.8, '#' + L);
    await p.addStyleTag({ content: '.top a{display:none!important}' });
    const ow = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
    console.log(L, 'email layout', ow.join('/'));
    const groups = [['1', '1b'], ['2'], ['3'], ['4'], ['5'], ['6'], ['7a', '7']];
    let i = 0;
    for (const g of groups) {
      i++;
      const box = await p.evaluate(({ L, g }) => {
        const d = document.getElementById('issue-' + L);
        const rs = g.map(s => d.querySelector(`[data-slice="${s}"]`).getBoundingClientRect());
        const top = Math.min(...rs.map(r => r.top)) + scrollY, bottom = Math.max(...rs.map(r => r.bottom)) + scrollY;
        return { x: 0, y: top, width: document.documentElement.clientWidth, height: bottom - top };
      }, { L, g });
      await p.screenshot({ path: path.join(dir, 'email', `${L}-${i}.jpg`), type: 'jpeg', quality: 88, clip: box, fullPage: true });
    }
    if (previews) await p.screenshot({ path: path.join(previews, `sum-${L}-email.png`), fullPage: true });
    await p.context().close();
  }
  console.log('errors', JSON.stringify(errs));
  await b.close();
  fs.unlinkSync(wrapped);
})();
