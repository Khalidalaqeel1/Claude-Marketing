const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 2000, height: 1414 }, deviceScaleFactor: 1.68 });
  await page.goto('file://' + path.join(dir, 'sheet.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(dir, 'Baja-Mushakkal-Applications.jpg'), type: 'jpeg', quality: 92 });
  await page.pdf({ path: path.join(dir, 'Baja-Mushakkal-Applications.pdf'), width: '2000px', height: '1414px', printBackground: true, pageRanges: '1' });
  await browser.close();
})();
