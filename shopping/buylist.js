const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + __dirname + '/buy-list.html');
  await p.pdf({ path: __dirname + '/buy-list.pdf', format: 'A4', printBackground: true });
  await p.setViewportSize({ width: 794, height: 1123 });
  await p.screenshot({ path: __dirname + '/buy-preview.png', fullPage: true });
  await b.close();
})();
