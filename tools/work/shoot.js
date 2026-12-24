// Full-page screenshots of hillo-site pages at 390, 1024 and 1440, for checking before a PR.
// Usage: node tools/work/shoot.js <base url> <out dir> [paths...]
// Reports horizontal overflow and console errors.
const { chromium } = require('playwright');
const fs = require('fs');
const [base = 'http://localhost:8850', out = '/tmp/hillo-shots', ...paths] = process.argv.slice(2);
const pages = paths.length ? paths : ['/', '/work/', '/work/fernlow/'];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const w of [390, 1024, 1440]) {
    const c = await b.newContext({ viewport: { width: w, height: w === 390 ? 844 : 900 }, deviceScaleFactor: 1 });
    for (const p of pages) {
      const pg = await c.newPage();
      const errs = [];
      pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      pg.on('pageerror', e => errs.push(e.message));
      await pg.goto(base + p + (p.includes('?') ? '&' : '?') + 'r=' + Date.now(), { waitUntil: 'networkidle' });
      const h = await pg.evaluate(() => document.body.scrollHeight);
      for (let y = 0; y < h; y += 500) { await pg.evaluate(y => scrollTo(0, y), y); await pg.waitForTimeout(120); }
      await pg.waitForTimeout(2500);
      await pg.evaluate(() => scrollTo(0, 0));
      await pg.waitForTimeout(300);
      const ov = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      const name = (p.replace(/\//g, '_').replace(/^_|_$/g, '') || 'home') + '-' + w + '.png';
      await pg.screenshot({ path: out + '/' + name, fullPage: true });
      console.log(name, ov > 0 ? 'OVERFLOW ' + ov : '', errs.filter(e => !/fonts\.g/.test(e)).join(' | '));
      await pg.close();
    }
    await c.close();
  }
  await b.close();
})();
