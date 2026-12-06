const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + __dirname + '/cut-sheets.html');
  await p.pdf({ path: __dirname + '/cut-sheets.pdf', preferCSSPageSize: true, printBackground: true });
  await p.setViewportSize({ width: 1123, height: 794 });
  await p.screenshot({ path: process.argv[2] || (__dirname + '/cut-preview.png'), fullPage: true });
  await b.close();
})();
