const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch({ headless: true, executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe' });
  try {
    const pages = await Promise.all([0, 1, 2].map(async () => {
      const page = await browser.newPage();
      await page.goto('file:///D:/workspace/Computer-Networks-2026Fall/labs/lab6/ws_practice/danmu.html');
      await page.waitForFunction(() => typeof window.$ === 'function');
      return page;
    }));
    for (let i = 0; i < pages.length; i++) {
      const message = `Lab6 test from tab ${i + 1}`;
      await pages[i].locator('#danmakutext').fill(message);
      await pages[i].locator('.send').click();
      await Promise.all(pages.map(page => page.locator('.bullet').filter({ hasText: message }).waitFor()));
      console.log(`${message}: received by all three browser pages`);
    }
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exit(1); });
