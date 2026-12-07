// Combine the build figures into one vector PDF (A3 landscape, one figure per page).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const figs = ['build-3-overall-cn', 'build-1-cabinets-cn', 'build-8-layout-cn', 'build-4-sink-cn', 'build-2-bed-cn', 'build-7-table-cn', 'build-6-cut-cn'];
(async () => {
  const html = `<!doctype html><meta charset="utf-8"><style>
@page{size:A3 landscape;margin:7mm}html,body{margin:0}
.p{width:406mm;height:283mm;display:flex;align-items:center;justify-content:center;page-break-after:always}
.p:last-child{page-break-after:auto}img{max-width:406mm;max-height:283mm}</style>` +
    figs.map(f => `<div class="p"><img src="${f}.svg"></div>`).join('');
  const b = await chromium.launch();
  const pg = await b.newPage();
  const tmp = path.join(__dirname, '_final.html');
  fs.writeFileSync(tmp, html);
  await pg.goto('file://' + tmp, { waitUntil: 'load' });
  await pg.pdf({ path: path.join(__dirname, 'final-drawings.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close();
  fs.unlinkSync(tmp);
})();
