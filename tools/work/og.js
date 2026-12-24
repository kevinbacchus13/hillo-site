// Share images (1200x630) for /work/ and each case, rendered from HTML with the site's own fonts.
// Run from the repo root with a local server on the repo:  node tools/work/og.js http://localhost:8850
const { chromium } = require('playwright');
const { execSync } = require('child_process');
const base = process.argv[2] || 'http://localhost:8850';
const cases = JSON.parse(execSync(`python3 -c "import sys,json;sys.path.insert(0,'tools/work');from cases import CASES;print(json.dumps([{k:c[k] for k in ('slug','name','kind','town','title','bg','dark')} for c in CASES]))"`).toString());
const fonts = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@500;600&family=Funnel+Display:wght@600&display=block">';
const wm = '<span class="wm">h<span class="i">ı</span>llo</span>';
const css = `*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;font-family:Figtree,sans-serif;color:#14213d;background:#fff;position:relative}
.wm{font-family:"Funnel Display";font-weight:600;letter-spacing:-.045em;font-size:44px;line-height:1;display:inline-block}.wm .i{position:relative}.wm .i::after{content:"";position:absolute;left:50%;top:.06em;width:.165em;height:.165em;margin-left:-.0825em;border-radius:50%;background:#2f7de1}
.txt{position:absolute;left:64px;top:64px;bottom:60px;width:440px;display:flex;flex-direction:column;gap:22px}
.tag{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;font-size:20px;font-weight:600;border:2px solid #dde4ec;border-radius:99px;padding:8px 16px}.tag::before{content:"";width:10px;height:10px;border-radius:50%;background:#2f7de1}
h1{font-size:50px;line-height:1.04;letter-spacing:-.03em;font-weight:500}p{font-size:22px;color:#5b6478}.foot{margin-top:auto}
.panel{position:absolute;right:0;top:0;bottom:0;width:640px;overflow:hidden}
.desk{position:absolute;left:56px;top:96px;width:620px;border-radius:12px 12px 0 0;overflow:hidden;box-shadow:0 30px 60px -20px rgba(0,0,0,.45)}.desk img{display:block;width:100%}
.ph{position:absolute;left:400px;top:170px;width:190px;border-radius:26px;overflow:hidden;box-shadow:0 0 0 6px #0f1626,0 30px 60px -20px rgba(0,0,0,.55)}.ph img{display:block;width:100%}`;
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const c of cases) {
    await pg.setContent(`<!doctype html><html><head><base href="${base}/">${fonts}<style>${css}</style></head><body>
      <div class="txt"><span class="tag">Concept</span><h1>${c.title}.</h1><p>${c.name} · ${c.kind} · ${c.town}</p><div class="foot">${wm}</div></div>
      <div class="panel" style="background:${c.bg}"><div class="desk"><img src="work/img/${c.slug}/d.webp"></div><div class="ph"><img src="work/img/${c.slug}/m.webp"></div></div></body></html>`, { waitUntil: 'networkidle' });
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: `work/img/${c.slug}/og.jpg`, type: 'jpeg', quality: 84 });
    console.log(c.slug);
  }
  const phones = cases.slice(0, 5).map((c, i) => `<div style="position:absolute;left:${560 + i * 128}px;top:${120 + (i % 2) * 60}px;width:150px;border-radius:22px;overflow:hidden;box-shadow:0 0 0 5px #0f1626,0 30px 50px -20px rgba(0,0,0,.5)"><img style="display:block;width:100%" src="work/img/${c.slug}/m.webp"></div>`).join('');
  await pg.setContent(`<!doctype html><html><head><base href="${base}/">${fonts}<style>${css}</style></head><body>
    <div class="txt" style="width:480px"><span class="tag">Concept work</span><h1>Seven trades. Seven sites that book.</h1><p>Websites and WhatsApp booking for Garden Route businesses.</p><div class="foot">${wm}</div></div>
    <div class="panel" style="background:#e9f1f8;width:660px"></div>${phones}</body></html>`, { waitUntil: 'networkidle' });
  await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: 'work/img/og.jpg', type: 'jpeg', quality: 84 });
  await b.close();
})();
