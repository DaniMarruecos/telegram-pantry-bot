// Genera regalo/marco.png (1920×1080) a partir de marco.html.
// Uso: node regalo/hacer-marco.js ["12-18 de marzo"]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const q = process.argv[2] ? '?fechas=' + encodeURIComponent(process.argv[2]) : '';
  await p.goto('file://' + path.join(__dirname, 'marco.html') + q);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.locator('#m').screenshot({ path: path.join(__dirname, 'marco.png') });
  await b.close(); console.log('OK: regalo/marco.png');
})();
