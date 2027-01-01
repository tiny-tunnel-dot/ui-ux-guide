// Tests measure.js in a real browser: for each rule, one page that breaks it and one that doesn't.
// Needs playwright-core and Chrome: NODE_PATH=<folder that has playwright-core> node --test tests/test_measure.js
const { describe, test, before, after } = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { chromium } = require('playwright-core');

const ROOT = path.join(__dirname, '..');
const measure = eval('(' + fs.readFileSync(path.join(ROOT, 'skills', 'ux-check', 'measure.js'), 'utf8') + ')');
const STRICT = "default-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'";
const LOOK = `*{box-sizing:border-box}body{margin:0;padding:24px;font:16px/1.5 Arial;color:#222;background:#fff}
h1{font-size:32px;line-height:1.2;margin:0 0 16px}p{margin:0 0 16px;max-width:60ch}
.b{display:inline-block;padding:0 24px;min-height:48px;min-width:48px;font:16px/48px Arial;border:0;background:#123;color:#fff}`;
const SAY = 'We keep a table for you until fifteen minutes after the time you picked, and then we give it to the next people waiting by the door. ';
const svg = (w, h) => `data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><rect width="100%" height="100%" fill="#9ab"/></svg>`)}`;

// [what it is, the rule, the page that breaks it, the page that doesn't]
const PAIRS = [
  ['body text', 'Text big enough to read', `<p style="font-size:14px">${SAY}</p>`, `<p>${SAY}</p><small style="font-size:13px">Photo: the back bar</small>`],
  ['tiny words', 'Text big enough to read', `<span style="font-size:11px">Closed</span>`, `<span style="font-size:12px">Closed</span>`],
  ['contrast, a hair under and a hair over', 'Text that stands out', `<p style="color:#777">Ask at the bar</p>`, `<p style="color:#767676">Ask at the bar</p>`],
  ['contrast through see-through words', 'Text that stands out', `<p style="opacity:.5">Ask at the bar</p>`, `<p style="opacity:.9">Ask at the bar</p>`],
  ['big words need less', 'Text that stands out', `<p style="color:#999;font-size:24px">Ask</p>`, `<p style="color:#888;font-size:24px">Ask</p>`],
  ['long lines', 'Lines that aren’t too wide', `<p style="max-width:none">${SAY.repeat(5)}</p>`, `<p>${SAY.repeat(5)}</p>`],
  ['centered', 'Paragraphs that start at the same edge', `<p style="text-align:center">${SAY.repeat(3)}</p>`, `<p style="text-align:center">Open late</p>`],
  ['tight paragraph', 'Loose paragraphs, tight headlines', `<p style="line-height:1.2">${SAY.repeat(2)}</p>`, `<p>${SAY.repeat(2)}</p>`],
  ['loose headline', 'Loose paragraphs, tight headlines', `<h1 style="line-height:1.8;max-width:300px">A long night out for you and your friends</h1>`, `<h1 style="max-width:300px">A long night out for you and your friends</h1>`],
  ['prices', 'Prices that line up', `<ul>${['$9', '$12.50', '$110.00'].map((p) => `<li style="display:flex;gap:16px"><span>Drink</span><b class="p">${p}</b></li>`).join('')}</ul>`,
    `<table style="width:200px;font-variant-numeric:tabular-nums">${['$9.00', '$12.50', '$110.00'].map((p) => `<tr><td>Drink</td><td style="text-align:right">${p}</td></tr>`).join('')}</table>`],
  ['fonts', 'Two fonts at most', `<p style="font-family:Georgia,serif">One</p><p style="font-family:'Courier New',monospace">Two</p><p>Three</p>`, `<p style="font-family:Georgia,serif">One</p><p>Two</p>`],
  ['words on a photo', 'Words you can read on any photo', `<div style="background:linear-gradient(90deg,#000,#fff);color:#fff;padding:24px;width:300px">Live music every Friday night</div>`,
    `<div style="background:linear-gradient(#0009,#0009),linear-gradient(90deg,#000,#fff);color:#fff;padding:24px;width:300px">Live music every Friday night</div>`],
  ['a photo that isn’t a parent', 'Words you can read on any photo', `<div style="position:relative;height:100px"><div style="position:absolute;inset:0;background:linear-gradient(90deg,#333,#fff)"></div><b style="position:absolute;left:8px;right:8px;top:8px;color:#fff">Live music every Friday night, and trivia on Tuesdays</b></div>`, `<p>Live music</p>`],
  ['gray on color', 'No gray text on a colored background', `<div style="background:#1446a0;padding:16px;color:#aaa">Seats four</div>`, `<div style="background:#1446a0;padding:16px;color:#dbe6ff">Seats four</div>`],
  ['gaps', 'Gaps from one short list', `<div style="display:grid;gap:13px"><div>A</div><div>B</div><div>C</div></div>`, `<div style="display:grid;gap:16px"><div>A</div><div>B</div><div>C</div></div>`],
  ['stretched photo', 'Photos cropped, never stretched', `<img src="${svg(400, 200)}" style="width:200px;height:200px">`, `<img src="${svg(400, 200)}" style="width:200px;height:200px;object-fit:cover">`],
  ['corners', 'Smaller corners inside bigger ones', `<div style="border:1px solid #333;border-radius:24px;padding:16px;width:240px"><div style="background:#ddd;border-radius:24px;height:80px"></div></div>`,
    `<div style="border:1px solid #333;border-radius:24px;padding:15px;width:240px"><div style="background:#ddd;border-radius:8px;height:80px"></div></div>`],
  ['small button', 'Buttons a thumb can hit', `<button style="height:30px">Four people</button>`, `<button class="b">Four people</button><p>You can <a href="#x">read the house rules</a> before you come.</p>`],
  ['a bigger area you can’t see', 'Buttons a thumb can hit', `<button style="height:30px;width:60px">Four</button>`, `<style>.r{position:relative;height:30px;width:60px;margin:24px}.r::after{content:"";position:absolute;inset:-10px}</style><button class="r">Four</button>`],
  ['buttons too close', 'Buttons a thumb can hit', `<button class="b">Edit</button><a class="b" href="#x">Remove</a>`, `<button class="b">Edit</button> <a class="b" href="#x" style="margin-left:16px">Remove</a>`],
  ['no label', 'Labels that stay put', `<input placeholder="Phone" style="height:48px">`, `<label for="a" style="display:block">Phone</label><input id="a" style="height:48px;min-width:48px">`],
  ['what people type', 'Text big enough to read', `<label for="a" style="display:block">Phone</label><input id="a" style="height:48px;font-size:14px">`, `<label for="a" style="display:block">Phone</label><input id="a" style="height:48px;font-size:16px">`],
  ['the gray words in a box', 'Text that stands out', `<style>input::placeholder{color:#999}</style><label for="a" style="display:block">How long?</label><input id="a" placeholder="2 hours" style="height:48px;font-size:16px">`,
    `<style>input::placeholder{color:#666}</style><label for="a" style="display:block">How long?</label><input id="a" placeholder="2 hours" style="height:48px;font-size:16px">`],
  ['what’s picked in a list', 'Text that stands out', `<label for="a" style="display:block">Why?</label><select id="a" style="height:48px;font-size:16px;color:#999;background:#fff"><option>Birthday</option></select>`,
    `<label for="a" style="display:block">Why?</label><select id="a" style="height:48px;font-size:16px;color:#222;background:#fff"><option>Birthday</option></select>`],
  ['a label inside the box', 'Labels that stay put', `<div style="position:relative"><label for="a" style="position:absolute;left:8px;top:12px">Phone</label><input id="a" style="height:48px"></div>`, `<div>Phone</div><input style="height:48px">`],
  ['icon', 'A word with every icon', `<button class="b" aria-label="Menu"><svg width="24" height="24"><path d="M0 0h24v24z"/></svg></button>`, `<button class="b"><svg width="24" height="24"><path d="M0 0h24v24z"/></svg> Menu</button><button class="b" style="margin-left:16px">+</button>`],
  ['sideways', 'Nothing scrolls sideways', `<div style="width:700px;background:#eee">Wide</div>`, `<div style="overflow-x:auto"><div style="width:700px;background:#eee">Wide</div></div>`],
  // It jumps only once something's been drawn. Chrome doesn't count a jump before that, and a slow machine draws late
  ['a jump', 'Nothing jumps while it loads', `<div id="ad"></div><h1>Check in</h1><p>${SAY.repeat(4)}</p><script>new PerformanceObserver((l,o)=>{o.disconnect();setTimeout(()=>ad.style.height='300px',100)}).observe({type:'paint',buffered:true})</script>`, `<div style="height:300px"></div><h1>Check in</h1><p>${SAY.repeat(4)}</p>`],
  ['slow menu', 'Movement that’s quick', `<div style="transition:transform .9s">Menu</div>`, `<style>@media (prefers-reduced-motion:no-preference){.m{transition:transform .2s}}</style><div class="m">Menu</div>`],
  ['moves when asked not to', 'Movement that’s quick', `<div style="transition:transform .2s">Menu</div>`, `<div style="transition:color .2s">Menu</div>`],
];

let browser, server, site, pages = {}, asked = [];
before(async () => {
  server = http.createServer((req, res) => {
    asked.push(req.method + ' ' + req.url);
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'content-security-policy': STRICT });
    res.end(pages[req.url] || '');
  });
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  site = `http://127.0.0.1:${server.address().port}`;
  browser = await chromium.launch({ channel: process.env.UX_CHECK_CHANNEL || 'chrome' });
});
after(async () => { await browser?.close(); server.close(); });

const run = async (body, wait = 700) => {
  const url = '/' + Object.keys(pages).length;
  pages[url] = `<!doctype html><meta name="viewport" content="width=device-width"><title>t</title><style>${LOOK}</style><body>${body}`;
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await page.goto(site + url); await page.waitForTimeout(wait);
  const got = await measure(page);
  return { page, got, url };
};

// Most of a run is waiting for a page to settle, so eight go at once
describe('measure.js', { concurrency: 8 }, () => {

for (const [what, rule, bad, good] of PAIRS) test(`${rule}: ${what}`, async () => {
  const [broken, followed] = await Promise.all([run(bad), run(good)]);
  await broken.page.close(); await followed.page.close();
  assert.ok(broken.got.short[rule], `missed it: ${JSON.stringify(broken.got.short)}`);
  assert.ok(!followed.got.short[rule], `false alarm: ${JSON.stringify(followed.got.short[rule])}`);
  assert.ok(followed.got.nothingFound.includes(rule) || followed.got.partlyChecked[rule], 'the rule’s name is spelled two ways');
});

test('it leaves the page as it was, and asks the site for nothing', async () => {
  const { page, url } = await run(`<h1>Book</h1><label for="n">Name</label><input id="n"><form method="post"><button>Send</button></form><div style="height:3000px"></div>`);
  await page.setViewportSize({ width: 700, height: 500 });
  await page.fill('#n', 'Sam'); await page.evaluate(() => scrollTo(0, 900));
  const html = await page.content();
  await measure(page);
  assert.equal(await page.content(), html);
  assert.equal(await page.inputValue('#n'), 'Sam');
  assert.equal(await page.evaluate(() => scrollY), 900);
  assert.deepEqual(page.viewportSize(), { width: 700, height: 500 });
  assert.equal(await page.evaluate(() => document.adoptedStyleSheets.length + Object.keys(window).filter((k) => k.startsWith('__uxCheck')).length), 0);
  assert.deepEqual(asked.filter((a) => a.split(' ')[1] === url), ['GET ' + url], 'it reloaded or sent something');
  await page.close();
});

test('it never says “nothing found” about what it can’t see', async () => {
  // A name drawn in pale shapes, and a box the page's own code slides for two seconds
  const { page, got } = await run(`<div style="background:#8ab857"><svg width="300" height="60" aria-label="Sam"><path fill="#eef3a0" d="M0 0h40v60H0zM60 0h40v60H60z"/></svg></div><div id="m" style="width:48px;height:48px;background:#123"></div>
    <script>const go=(t)=>{m.style.transform='translateX('+Math.min(t/10,200)+'px)';if(t<2000)requestAnimationFrame(go)};requestAnimationFrame(go)</script>`);
  for (const rule of ['Movement that’s quick', 'Text that stands out', 'Words you can read on any photo']) {
    assert.ok(!got.short[rule], 'it can see this now, so take the rule out of partlyChecked');
    assert.ok(!got.nothingFound.includes(rule), `it says nothing’s wrong with “${rule}”, and it can’t know`);
    assert.ok(got.partlyChecked[rule]);
  }
  await page.close();
});

test('it reads faint words that cross from one slice of a long page to the next', async () => {
  const { page, got } = await run(`<p style="position:absolute;top:3960px;left:24px;width:300px;margin:0;color:#bbb">${SAY}</p><div style="height:9000px"></div>`);
  assert.ok(got.short['Text that stands out']);
  await page.close();
});

test('the same fault many times is one line, with a count', async () => {
  const { page, got } = await run(`<div style="display:grid;gap:16px">${[2, 3, 4, 5, 6].map((n) => `<button class="chip" style="height:30px">${n} people</button>`).join('')}</div>`);
  const list = got.short['Buttons a thumb can hit'];
  assert.equal(list.length, 1); assert.equal(list[0].times, 5);
  await page.close();
});

test('it spells each rule the way the guide does', async () => {
  const names = [...fs.readFileSync(path.join(ROOT, 'rules', 'full.md'), 'utf8').matchAll(/^#### UI \d+\. (.+)$/gm)].map((m) => m[1]);
  const { page, got } = await run('<h1>Hello</h1>');
  for (const rule of [...got.nothingFound, ...Object.keys(got.partlyChecked), ...PAIRS.map((p) => p[1])]) assert.ok(names.includes(rule), rule);
  await page.close();
});

});
