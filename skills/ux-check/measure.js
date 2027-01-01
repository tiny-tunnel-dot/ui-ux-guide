async (page) => {
  // Measures the open page against the guide's UI rules that have a number, and returns what falls short.
  // Run it with Playwright's "run code" tool. It never reloads, clicks or types, so it's safe on a live page and
  // halfway through a form. It resizes the window and scrolls, then puts both back. tests/test_measure.js in the guide's repo tests it.
  // Rules go by name, because their numbers move when the guide grows.

  const PHONE = [390, 844], DESK = [1440, 900], SMALLEST = [320, 640];

  // ---- These run inside the page ----

  const shifts = () => new Promise((done) => {
    // Google's score: the worst burst of jumps, with gaps under 1 second and 5 seconds at most.
    let score = 0, sum = 0, first = 0, last = 0;
    const moved = new Set();
    try {
      new PerformanceObserver((list) => {
        for (const jump of list.getEntries()) {
          if (jump.hadRecentInput) continue;
          const same = sum && jump.startTime - last < 1000 && jump.startTime - first < 5000;
          if (!same) { sum = 0; first = jump.startTime; }
          sum += jump.value; last = jump.startTime; score = Math.max(score, sum);
          for (const s of jump.sources || []) {
            const el = s.node && (s.node.nodeType === 1 ? s.node : s.node.parentElement);
            if (el) moved.add(el.tagName.toLowerCase() + ' “' + (el.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 40) + '”');
          }
        }
      }).observe({ type: 'layout-shift', buffered: true });
    } catch { return done(null); }
    setTimeout(() => done({ score: Math.round(score * 1000) / 1000, moved: [...moved].slice(0, 5) }), 400);
  });

  const scrollThrough = async () => {
    // Wakes up photos and sections that wait until they're scrolled to.
    const rest = (ms) => new Promise((r) => setTimeout(r, ms));
    for (let y = 0, n = 0; y < document.documentElement.scrollHeight && n < 60; y += innerHeight * 0.8, n++) {
      scrollTo({ top: y, behavior: 'instant' }); await rest(60);
    }
    scrollTo({ top: 0, behavior: 'instant' });
    const photos = [...document.images].filter((i) => !i.complete).map((i) => i.decode().catch(() => {}));
    await Promise.race([Promise.all(photos), rest(3000)]);
    await rest(300);
  };

  const measure = async ({ phone, sidewaysOnly }) => {
    const found = [], style = (el) => getComputedStyle(el), px = (v) => parseFloat(v) || 0;
    const round = (n) => Math.round(n * 10) / 10;
    const words = (el) => (el.innerText || el.value || el.placeholder || el.alt || el.getAttribute('aria-label') || el.title || '')
      .toString().trim().replace(/\s+/g, ' ');
    const tag = (el) => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
      [...el.classList].slice(0, 2).map((c) => '.' + c).join('');
    const where = (el) => tag(el) + (words(el) ? ' “' + words(el).slice(0, 48) + '”' : '');
    const add = (rule, el, got, more = {}) =>
      found.push({ rule, where: where(el), got, like: el.tagName + [...el.classList].slice(0, 2).join('.') + got, ...more });
    const seen = (el) => {
      if (!el.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true, opacityProperty: true, visibilityProperty: true })) return false;
      const r = el.getBoundingClientRect(), s = style(el);
      if (r.width <= 1 || r.height <= 1 || r.right + scrollX <= 0 || r.bottom + scrollY <= 0) return false;
      return !/rect\(0(px)?,? 0(px)?,? 0(px)?,? 0(px)?\)/.test(s.clip) && !/inset\((50|100)%/.test(s.clipPath);
    };
    const all = [...document.body.querySelectorAll('*')].filter((el) => !el.closest('script,style,noscript,template'));
    const inScroller = (el) => {
      for (let p = el.parentElement; p && p !== document.body; p = p.parentElement)
        if (/auto|scroll|hidden|clip/.test(style(p).overflowX)) return true;
      return false;
    };

    // Nothing scrolls sideways
    const room = document.documentElement.clientWidth, wide = document.documentElement.scrollWidth;
    if (wide > room + 1) {
      const over = all.filter((el) => seen(el) && el.getBoundingClientRect().right > room + 1 && !inScroller(el));
      const worst = over.filter((el) => !over.some((o) => o !== el && el.contains(o))).slice(0, 4);
      const cut = [document.documentElement, document.body].some((el) => /hidden|clip/.test(style(el).overflowX));
      found.push({ rule: 'Nothing scrolls sideways', where: worst.map(where).join(', ') || 'the page',
        got: `${wide}px wide in a ${room}px window` + (cut ? ', and the part that sticks out is cut off' : ''), like: 'sideways' });
    }
    if (sidewaysOnly) return { found };

    // Words, and the block each one sits in
    const isInline = (el) => /^(inline|contents)$/.test(style(el).display);
    const blockOf = (el) => { while (isInline(el) && el.parentElement) el = el.parentElement; return el; };
    const texts = [], blocks = new Map();
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let node; (node = walker.nextNode());) {
      const el = node.parentElement;
      if (!node.data.trim() || !el || el.closest('script,style,noscript,template,select')) continue;
      if (!el.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true, opacityProperty: true, visibilityProperty: true })) continue;
      const block = blockOf(el);
      if (!isInline(el) && !seen(el) || !seen(block)) continue;
      const range = document.createRange(); range.selectNodeContents(node);
      const rects = [...range.getClientRects()].filter((r) => r.width > 1 && r.height > 1);
      if (!rects.length) continue;
      texts.push({ el, node, rects });
      if (!blocks.has(block)) blocks.set(block, []);
      blocks.get(block).push(node);
    }
    const linesOf = (nodes) => {
      const lines = [], range = document.createRange();
      for (const node of nodes) for (const m of node.data.matchAll(/\S+/g)) {
        range.setStart(node, m.index); range.setEnd(node, m.index + m[0].length);
        const r = range.getBoundingClientRect(), last = lines[lines.length - 1];
        if (!r.width) continue;
        if (last && r.top < last.bottom - r.height * 0.4 && r.left >= last.right - 2) { last.chars += m[0].length + 1; last.right = r.right; last.bottom = Math.max(last.bottom, r.bottom); }
        else lines.push({ chars: m[0].length, top: r.top, bottom: r.bottom, right: r.right });
      }
      return lines;
    };
    for (const [el, nodes] of blocks) {
      const s = style(el), size = px(style(nodes[0].parentElement).fontSize), lines = linesOf(nodes);
      const long = nodes.reduce((n, t) => n + t.data.trim().length, 0);
      const headline = /^H[1-6]$/.test(el.tagName) || el.closest('h1,h2,h3,h4,h5,h6') || size >= 24;
      const control = el.closest('button,[role=button],nav,pre,code');
      const small = el.closest('figcaption,caption,label,small,th');
      if (size < 12) add('Text big enough to read', el, `${round(size)}px`);
      else if (size < 16 && !headline && !control && !small && (long > 60 || lines.length > 2)) add('Text big enough to read', el, `${round(size)}px, and it reads as body text`);
      if (control || lines.length < 2) continue;
      const ratio = (s.lineHeight === 'normal' ? lines[1].top - lines[0].top : px(s.lineHeight)) / size;
      if (headline) { if (ratio < 0.99 || ratio > 1.36) add('Loose paragraphs, tight headlines', el, `a headline with lines ${round(ratio * 10) / 10} apart`); }
      else if (long > 60 && ratio < 1.49) add('Loose paragraphs, tight headlines', el, `a paragraph with lines ${Math.round(ratio * 100) / 100} apart`);
      if (lines.length > 2 && !headline) {
        const most = Math.max(...lines.map((l) => l.chars));
        if (most > 80) add('Lines that aren’t too wide', el, `${most} characters in the longest line`);
        if (/center|justify/.test(s.textAlign)) add('Paragraphs that start at the same edge', el, `${s.textAlign === 'center' ? 'centered' : 'stretched to both edges'}, ${lines.length} lines`);
      }
    }

    // Prices that line up: three or more numbers, one above the other
    const columns = new Map();
    for (const { el, node, rects } of texts) {
      if (!/^[-–(]?[$£€]?\d[\d,]*(\.\d+)?\)?$/.test(node.data.trim())) continue;
      const key = el.tagName + el.className + (el.closest('table,ul,ol,dl')?.tagName || '') + Math.round(el.getBoundingClientRect().right / 80);
      if (!columns.has(key)) columns.set(key, []);
      columns.get(key).push({ el, text: node.data.trim(), r: rects[0] });
    }
    for (const list of columns.values()) {
      if (list.length < 3 || new Set(list.map((n) => Math.round(n.r.top))).size < list.length || !list.some((n) => /[$£€.]/.test(n.text))) continue;
      const rights = list.map((n) => n.r.right), faults = [];
      if (Math.max(...rights) - Math.min(...rights) > 1.5) faults.push('right edges don’t line up');
      if (new Set(list.map((n) => (n.text.split('.')[1] || '').replace(/\D/g, '').length)).size > 1) faults.push('not the same number of decimals');
      const c = new OffscreenCanvas(1, 1).getContext('2d'), s = style(list[0].el);
      c.font = `${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;
      if (Math.abs(c.measureText('1111').width - c.measureText('8888').width) > 1 && !/tabular/.test(s.fontVariantNumeric) && !/tnum/.test(s.fontFeatureSettings)) faults.push('digits aren’t all the same width');
      if (faults.length) add('Prices that line up', list[0].el, faults.join(', '), { maybe: 'only if people compare or add these up' });
    }

    // Photos cropped, never stretched
    for (const img of document.images) {
      if (!seen(img) || !img.naturalWidth || !img.naturalHeight || style(img).objectFit !== 'fill') continue;
      const s = style(img), w = img.clientWidth - px(s.paddingLeft) - px(s.paddingRight), h = img.clientHeight - px(s.paddingTop) - px(s.paddingBottom);
      const off = Math.abs(h - w * img.naturalHeight / img.naturalWidth);
      if (off >= 2 && w > 24) add('Photos cropped, never stretched', img, `${Math.round(w)} by ${Math.round(h)}, which is ${Math.round(off)}px off its true shape`);
    }

    // Smaller corners inside bigger ones
    const boxed = (el) => {
      const s = style(el);
      return el.tagName === 'IMG' || px(s.borderTopWidth) > 0 && s.borderTopStyle !== 'none' || s.boxShadow !== 'none' ||
        s.backgroundImage !== 'none' || !/rgba\(0, 0, 0, 0\)|transparent/.test(s.backgroundColor);
    };
    const corner = (el) => { const r = el.getBoundingClientRect(); return Math.min(px(style(el).borderTopLeftRadius), r.width / 2, r.height / 2); };
    for (const el of all) {
      if (!boxed(el) || !seen(el)) continue;
      let outer = el.parentElement;
      while (outer && outer !== document.body && !(boxed(outer) && corner(outer) > 0)) outer = outer.parentElement;
      if (!outer || outer === document.body || style(outer).overflow !== 'visible') continue;
      const a = outer.getBoundingClientRect(), b = el.getBoundingClientRect(), big = corner(outer), small = corner(el);
      const gaps = [[b.left - a.left, b.top - a.top], [a.right - b.right, b.top - a.top], [b.left - a.left, a.bottom - b.bottom], [a.right - b.right, a.bottom - b.bottom]]
        .filter(([x, y]) => x >= 0 && y >= 0 && Math.abs(x - y) <= 4 && Math.max(x, y) <= 32);
      if (!gaps.length || Math.abs(b.width - b.height) < 2 && small >= b.width / 2 - 1) continue;
      const gap = Math.min(...gaps.map(([x, y]) => (x + y) / 2));
      if (gap < big ? Math.abs(small - (big - gap)) > 2 : small > big + 1)
        add('Smaller corners inside bigger ones', el, `${Math.round(small)}px corner, ${Math.round(gap)}px inside a ${Math.round(big)}px one` + (gap < big ? `: ${Math.round(big - gap)}px would match` : ''));
    }

    // Gaps from one short list: between neighbors, and inside anything with an edge you can see
    const gaps = {}, onList = [0, 1, 2, 8, 16, 24, 32, 48, 64, 96, 128];
    const gap = (v, el, what) => {
      v = Math.round(v);
      if (v < 0 || v > 128) return;
      const near = onList.find((n) => Math.abs(n - v) <= 1), key = near ?? v;
      gaps[key] = gaps[key] || { times: 0, where: what + ' ' + where(el), ok: near !== undefined };
      gaps[key].times++;
    };
    for (const el of all) {
      if (!seen(el)) continue;
      const s = style(el), kids = [...el.children].filter((k) => seen(k) && !isInline(k) && !/absolute|fixed/.test(style(k).position));
      for (let i = 1; i < kids.length; i++) {
        const a = kids[i - 1].getBoundingClientRect(), b = kids[i].getBoundingClientRect();
        if (b.top >= a.bottom - 1) gap(b.top - a.bottom, kids[i], 'above');
        else if (b.left >= a.right - 1 && !/space|end|center/.test(s.justifyContent) && !px(style(kids[i]).marginLeft)) gap(b.left - a.right, kids[i], 'left of');
      }
      if (kids.length && boxed(el) && el.tagName !== 'IMG') { gap(px(s.paddingTop), el, 'inside the top of'); gap(px(s.paddingLeft), el, 'inside the left of'); }
    }
    const off = Object.entries(gaps).filter(([, g]) => !g.ok).sort((a, b) => b[1].times - a[1].times);
    if (off.length) found.push({ rule: 'Gaps from one short list', like: 'gaps', where: off.slice(0, 4).map(([v, g]) => `${v}px ${g.where}`).join('; '),
      got: `not on the list: ${off.slice(0, 10).map(([v, g]) => `${v}px ×${g.times}`).join(', ')}. On it: ${Object.values(gaps).filter((g) => g.ok).reduce((n, g) => n + g.times, 0)}` });

    // Labels that stay put
    const boxes = 'input:not([type=hidden],[type=checkbox],[type=radio],[type=button],[type=submit],[type=reset],[type=image],[type=range],[type=color],[type=file]),textarea,select';
    for (const box of document.querySelectorAll(boxes)) {
      if (!seen(box)) continue;
      const r = box.getBoundingClientRect();
      const ids = (box.getAttribute('aria-labelledby') || '').split(/\s+/).filter(Boolean).map((id) => document.getElementById(id));
      const label = [...(box.labels || []), ...ids].filter(Boolean).map((l) => texts.find((t) => l.contains(t.el) && !box.contains(t.el))).find(Boolean);
      const above = (q) => q.bottom <= r.top + 4 && q.bottom > r.top - 40 && q.left < r.right && q.right > r.left;
      const inside = (q) => q.top >= r.top - 2 && q.bottom <= r.bottom + 2 && q.left >= r.left && q.right <= r.right + 2;
      if (label && label.rects.some(inside)) add('Labels that stay put', box, 'its label is inside the box');
      else if (!label && !texts.some((t) => t.rects.some(above))) add('Labels that stay put', box, box.placeholder ? `only the gray words inside it, “${box.placeholder}”` : 'no label anyone can see');
      else if (label && !label.rects.some(above)) add('Labels that stay put', box, 'its label isn’t above it');
    }

    // What people type or pick, and the gray words that wait in the box. None of it is text on the page, so nothing above sees it
    const typed = [];
    for (const box of document.querySelectorAll(boxes)) {
      if (!seen(box)) continue;
      const s = style(box), r = box.getBoundingClientRect(), size = px(s.fontSize), empty = box.tagName !== 'SELECT' && !box.value && box.placeholder;
      if (size < 16) add('Text big enough to read', box, `${round(size)}px for what people type or pick`, { like: 'typed' + size });
      if (box.tagName !== 'SELECT' && !box.value && !empty && !/date|time|month|week/.test(box.type)) continue;
      const top = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
      if (r.bottom <= innerHeight && top !== box) continue;  // something's over it
      const look = empty ? getComputedStyle(box, '::placeholder') : s, left = px(s.borderLeftWidth) + px(s.paddingLeft);
      let see = parseFloat(look.opacity); if (!empty) see = 1;
      for (let p = box; p; p = p.parentElement) see *= parseFloat(style(p).opacity);
      const tall = Math.min(size * 1.2, r.height), y = box.tagName === 'TEXTAREA' ? r.top + px(s.borderTopWidth) + px(s.paddingTop) : r.top + (r.height - tall) / 2;
      typed.push({ where: where(box), like: 'box' + empty, color: look.webkitTextFillColor || look.color, see, off: box.disabled,
        rects: [[r.left + scrollX + left, y + scrollY, Math.min(80, r.width - left * 2), tall]], big: size >= 24 });
    }

    // What people tap
    const TAP = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=tab],[role=checkbox],[role=radio],[role=switch],[role=menuitem],[role=option],[onclick]';
    const taps = [...document.querySelectorAll(TAP)].filter((el) => seen(el) && !el.parentElement.closest('a[href],button,[role=button]')).map((el) => {
      let parts = [el, ...(isInline(el) ? el.querySelectorAll('*') : [])];
      if (/^(checkbox|radio)$/.test(el.type)) parts = [el, ...(el.labels || [])];
      const rs = parts.filter(seen).map((p) => p.getBoundingClientRect());
      const box = { left: Math.min(...rs.map((r) => r.left)), top: Math.min(...rs.map((r) => r.top)), right: Math.max(...rs.map((r) => r.right)), bottom: Math.max(...rs.map((r) => r.bottom)) };
      return { el, parts, ...box, w: box.right - box.left, h: box.bottom - box.top };
    });
    // Radios and ticks that are hidden behind a styled label still get tapped through it
    for (const label of document.querySelectorAll('label')) {
      const input = label.control;
      if (!input || !/^(checkbox|radio)$/.test(input.type) || seen(input) || !seen(label)) continue;
      const r = label.getBoundingClientRect();
      taps.push({ el: label, parts: [label], left: r.left, top: r.top, right: r.right, bottom: r.bottom, w: r.width, h: r.height });
    }
    if (phone) {
      const small = [];
      for (const t of taps) {
        const block = blockOf(t.el), inSentence = t.el.tagName === 'A' && isInline(t.el) && words(block).length > words(t.el).length + 12;
        if (inSentence || t.w >= 43.5 && t.h >= 43.5) continue;
        // A bigger area you can't see still counts, so press 21px out from the middle on the sides that fall short
        t.el.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' });
        const r = t.parts.length > 1 ? null : t.el.getBoundingClientRect();
        if (r) {
          const x = (r.left + r.right) / 2, y = (r.top + r.bottom) / 2;
          const hit = (dx, dy) => { const h = document.elementFromPoint(x + dx, y + dy); return h && (h === t.el || t.el.contains(h) || h.contains(t.el) && h.matches(TAP)); };
          if ((t.w >= 43.5 || hit(-21, 0) && hit(21, 0)) && (t.h >= 43.5 || hit(0, -21) && hit(0, 21))) continue;
        }
        small.push(t);
        add('Buttons a thumb can hit', t.el, `${Math.round(t.w)} by ${Math.round(t.h)}px` + (Math.min(t.w, t.h) < 24 ? ', under 24' : ''),
          { like: 'tap' + t.el.tagName + [...t.el.classList].slice(0, 2).join('.') + Math.round(t.h) });
      }
      scrollTo({ top: 0, behavior: 'instant' });
      for (let i = 0; i < taps.length; i++) for (let j = i + 1; j < taps.length; j++) {
        const a = taps[i], b = taps[j];
        if (a.el.contains(b.el) || b.el.contains(a.el) || a.parts.includes(b.el) || b.parts.includes(a.el)) continue;
        const dx = Math.max(a.left, b.left) - Math.min(a.right, b.right), dy = Math.max(a.top, b.top) - Math.min(a.bottom, b.bottom);
        if (Math.max(dx, dy) >= 7.5 || Math.min(dx, dy) >= 0) continue;
        if (a.h >= 43.5 && b.h >= 43.5 && a.el.tagName === b.el.tagName) continue;  // rows in a list, days in a calendar
        if ([a, b].some((t) => t.el.tagName === 'A' && isInline(t.el) && words(blockOf(t.el)).length > words(t.el).length + 12)) continue;
        add('Buttons a thumb can hit', a.el, `${Math.max(0, Math.round(Math.max(dx, dy)))}px from ${where(b.el)}`, { like: 'close' + a.el.tagName + [...a.el.classList].slice(0, 2).join('.') });
      }
    }

    // A word with every icon
    for (const t of taps) {
      if (/^(INPUT|SELECT|TEXTAREA)$/.test(t.el.tagName)) continue;
      const said = (t.el.innerText || '').trim();
      if (/[\p{L}\p{N}]{2,}|\p{N}/u.test(said) || /^[+\-−–]$/.test(said) || Math.min(t.w, t.h) > 72) continue;
      const picture = [...t.el.querySelectorAll('svg,img,i,span')].find(seen) || (style(t.el).backgroundImage !== 'none' && t.el);
      const sign = (t.el.getAttribute('aria-label') || t.el.title || '').trim();
      if (!picture && !said || /^(plus|minus|add one|one more|one fewer|one less|increase|decrease|more|less|fewer)$/i.test(sign)) continue;
      add('A word with every icon', t.el, `an icon and no word${sign ? `, though the code calls it “${sign}”` : ''}`, { like: 'icon' + sign });
    }

    // Movement that's quick
    const moves = /all|transform|translate|scale|rotate|left|right|top|bottom|margin|width|height|inset|opacity/;
    const secs = (v) => v.split(',').map((d) => (d.trim().endsWith('ms') ? parseFloat(d) / 1000 : parseFloat(d)) || 0);
    for (const el of all) {
      const s = style(el), props = s.transitionProperty.split(',').map((p) => p.trim()), times = secs(s.transitionDuration);
      props.forEach((p, i) => {
        const t = times[i % times.length];
        if (moves.test(p) && t > 0 && (t > 0.401 || t < 0.099)) add('Movement that’s quick', el, `${p} takes ${t} seconds`, { like: 'move' + p + t });
      });
      if (s.animationName !== 'none' && !s.animationIterationCount.includes('infinite'))
        for (const t of secs(s.animationDuration)) if (t > 0.401) add('Movement that’s quick', el, `an animation takes ${t} seconds`, { like: 'anim' + s.animationName + t });
    }

    // For the fonts and the contrast, which are finished outside the page
    const showing = new Set();
    const step = innerHeight / 2, end = document.documentElement.scrollHeight;
    for (let y = 0, n = 0; y < end && n < 120; y += step, n++) {
      scrollTo({ top: y, behavior: 'instant' });
      for (const t of texts) {
        if (showing.has(t) || y > 0 && t.early === false) continue;
        const range = document.createRange(); range.selectNodeContents(t.node);
        const r = [...range.getClientRects()].find((q) => q.width > 1 && q.height > 1);
        if (!r) continue;
        const x = (r.left + r.right) / 2, mid = (r.top + r.bottom) / 2;
        if (x < 0 || mid < 0 || x >= innerWidth || mid >= innerHeight) continue;
        const top = document.elementFromPoint(x, mid);
        // What's under a fixed bar at the top of the page is under it in the picture too
        if (top && (top === t.el || t.el.contains(top) || top.contains(t.el))) showing.add(t); else if (!y) t.early = false;
      }
    }
    scrollTo({ top: 0, behavior: 'instant' });
    const fonts = new Map(), samples = [];
    for (const t of showing) {
      const s = style(t.el), key = s.fontFamily;
      if (!fonts.has(key)) { fonts.set(key, { letters: 0, sample: samples.length, where: where(t.el) }); samples.push(t.el); }
      fonts.get(key).letters += t.node.data.trim().length;
    }
    window.__uxCheckSamples = samples;
    const items = [...showing].map((t) => {
      const s = style(t.el); let see = 1;
      for (let p = t.el; p; p = p.parentElement) see *= parseFloat(style(p).opacity);
      const rects = (() => { const q = document.createRange(); q.selectNodeContents(t.node); return [...q.getClientRects()]; })()
        .filter((r) => r.width > 1 && r.height > 1).slice(0, 12).map((r) => [r.left + scrollX, r.top + scrollY, r.width, r.height]);
      return { where: where(t.el), like: t.el.tagName + [...t.el.classList].slice(0, 2).join('.'), color: s.webkitTextFillColor || s.color, see, rects,
        big: px(s.fontSize) >= 24 || px(s.fontSize) >= 18.6 && parseInt(s.fontWeight) >= 700, off: !!t.el.closest(':disabled,[aria-disabled=true]') };
    });
    items.push(...typed);
    return { found, fonts: [...fonts].map(([family, f]) => ({ family, ...f })), items, height: document.documentElement.scrollHeight, covered: texts.length - showing.size,
      frames: document.querySelectorAll('iframe').length, sealed: all.filter((el) => el.shadowRoot).length };
  };

  const hideWords = (on) => {
    // A made sheet works where a page's own rules refuse an added style tag
    if (on) {
      const sheet = new CSSStyleSheet();
      sheet.replaceSync('*,*::before,*::after,*::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;text-decoration-color:transparent!important;caret-color:transparent!important;transition:none!important}');
      window.__uxCheckSheet = sheet; document.adoptedStyleSheets = [...document.adoptedStyleSheets, sheet];
    } else {
      document.adoptedStyleSheets = [...document.adoptedStyleSheets].filter((s) => s !== window.__uxCheckSheet);
      delete window.__uxCheckSheet; delete window.__uxCheckSamples;
    }
  };

  const contrast = async ({ picture, top, height, items }) => {
    const image = await createImageBitmap(new Blob([Uint8Array.from(atob(picture), (c) => c.charCodeAt(0))], { type: 'image/png' }));
    const g = new OffscreenCanvas(image.width, image.height).getContext('2d', { willReadFrequently: true });
    g.drawImage(image, 0, 0);
    const dot = new OffscreenCanvas(1, 1).getContext('2d', { willReadFrequently: true }), known = {};
    const rgba = (color) => known[color] || (known[color] = (dot.clearRect(0, 0, 1, 1), dot.fillStyle = '#000', dot.fillStyle = color, dot.fillRect(0, 0, 1, 1), [...dot.getImageData(0, 0, 1, 1).data]));
    const light = (c) => { const [r, gr, b] = c.map((v) => (v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4); return 0.2126 * r + 0.7152 * gr + 0.0722 * b; };
    const ratio = (a, b) => (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    const hex = (c) => '#' + c.map((v) => Math.round(v).toString(16).padStart(2, '0')).join('');
    const out = [];
    for (const item of items) {
      const [r, gr, b, a] = rgba(item.color), see = a / 255 * item.see, dots = [];
      if (see < 0.05) continue;  // words filled with a picture or a blend: for the eye
      for (const [x, y, w, h] of item.rects) {
        const X = Math.max(0, Math.round(x)), Y = Math.round(y - top), W = Math.min(Math.round(w), image.width - X), H = Math.min(Math.round(h), image.height - Y);
        if (Y < 0 || W < 1 || H < 1) continue;
        const d = g.getImageData(X, Y, W, H).data, skip = Math.max(1, Math.floor(W * H / 1500));
        for (let i = 0; i < W * H; i += skip) {
          const back = [d[i * 4], d[i * 4 + 1], d[i * 4 + 2]], front = [r, gr, b].map((v, k) => v * see + back[k] * (1 - see));
          dots.push({ back, front, c: ratio(light(front), light(back)), l: light(back) });
        }
      }
      if (!dots.length) continue;
      dots.sort((p, q) => p.c - q.c);
      const at = (k) => dots[Math.min(dots.length - 1, Math.floor(dots.length * k))], worst = at(0.03), ls = dots.map((d) => d.l).sort((p, q) => p - q);
      const varied = ls[Math.floor(ls.length * 0.97)] - ls[Math.floor(ls.length * 0.03)] > 0.04;
      const needs = varied || !item.big ? 4.5 : 3, c = Math.floor(worst.c * 100) / 100;
      const pale = (v) => Math.max(...v) - Math.min(...v), mid = at(0.5);
      const say = `${c} to 1 (${hex(worst.front)} on ${hex(worst.back)}${varied ? ', its worst spot' : ''}), needs ${needs}` + (item.off ? '; it’s turned off' : '');
      if (c < needs) out.push({ rule: varied ? 'Words you can read on any photo' : 'Text that stands out', where: item.where, got: say, like: item.like + hex(mid.front) + (varied ? '' : hex(mid.back)) });
      if (!varied && pale(mid.front) <= 20 && Math.max(...mid.front) > 50 && Math.min(...mid.front) < 225 && pale(mid.back) >= 50)
        out.push({ rule: 'No gray text on a colored background', where: item.where, got: `${hex(mid.front)} on ${hex(mid.back)}, ${c} to 1`, like: 'gray' + item.like + hex(mid.back) });
    }
    return out;
  };

  const stillMoves = () => {
    const moves = /all|transform|translate|scale|rotate|left|right|top|bottom|margin|width|height|inset/, out = [];
    const long = (v) => v.split(',').some((d) => (d.trim().endsWith('ms') ? parseFloat(d) / 1000 : parseFloat(d)) > 0.011);
    for (const el of document.body.querySelectorAll('*')) {
      const s = getComputedStyle(el);
      if (long(s.transitionDuration) && moves.test(s.transitionProperty) || s.animationName !== 'none' && long(s.animationDuration))
        out.push(el.tagName.toLowerCase() + [...el.classList].slice(0, 2).map((c) => '.' + c).join(''));
    }
    return [...new Set(out)];
  };

  // ---- The run ----

  const before = page.viewportSize(), scroll = await page.evaluate(() => [scrollX, scrollY]);
  const raw = [], notes = [];
  const jump = await page.evaluate(shifts);  // first, because resizing could move things
  if (!jump) notes.push('This browser doesn’t give a shift score.');
  else if (jump.score > 0.1) raw.push({ rule: 'Nothing jumps while it loads', where: jump.moved.join(', '), got: `a shift score of ${jump.score}, over 0.1`, like: 'jump', at: 'as it opened' });

  try {
    for (const [width, height] of [PHONE, DESK, SMALLEST]) {
      await page.setViewportSize({ width, height });
      await page.waitForTimeout(400);
      await page.evaluate(scrollThrough);
      const got = await page.evaluate(measure, { phone: width === PHONE[0], sidewaysOnly: width === SMALLEST[0] });
      raw.push(...got.found.map((f) => ({ ...f, at: width })));
      if (width === SMALLEST[0]) continue;

      // The fonts that were really drawn, not just asked for
      const drawn = new Map();
      try {
        const chrome = await page.context().newCDPSession(page);
        await chrome.send('DOM.enable'); await chrome.send('CSS.enable'); await chrome.send('DOM.getDocument');
        for (const f of got.fonts) {
          const { result } = await chrome.send('Runtime.evaluate', { expression: `window.__uxCheckSamples[${f.sample}]` });
          const { nodeId } = await chrome.send('DOM.requestNode', { objectId: result.objectId });
          const { fonts } = await chrome.send('CSS.getPlatformFontsForNode', { nodeId });
          for (const d of fonts) {
            if (/emoji/i.test(d.familyName)) { raw.push({ rule: 'One icon family', where: f.where, got: 'an emoji', like: 'emoji' + f.where, at: width, maybe: 'only if it’s used as an icon' }); continue; }
            if (/symbol|icon|awesome|dingbat/i.test(d.familyName)) continue;
            drawn.set(d.familyName, drawn.get(d.familyName) || f.where);
          }
        }
        await chrome.detach();
      } catch { for (const f of got.fonts) drawn.set(f.family.split(',')[0].replace(/["']/g, '').trim(), f.where); }
      if (drawn.size > 2) raw.push({ rule: 'Two fonts at most', where: [...drawn].map(([n, w]) => `${n}: ${w}`).join('; '), got: `${drawn.size} fonts`, like: 'fonts', at: width });

      // A picture of the page with its words taken out shows what's really behind each one
      const SLICE = 4000;
      await page.evaluate(hideWords, true);
      try {
        for (let top = 0; top < Math.min(got.height, 40000); top += SLICE) {
          // Words go with the slice they start in, and the picture runs on to where the last of them ends
          const items = got.items.filter((i) => i.rects.length && i.rects[0][1] >= top && i.rects[0][1] < top + SLICE);
          if (!items.length) continue;
          const end = items.reduce((far, i) => i.rects.reduce((low, r) => Math.max(low, Math.ceil(r[1] + r[3])), far), top + SLICE);
          const tall = Math.min(end - top, got.height - top, SLICE * 3);
          const shot = await page.screenshot({ fullPage: true, scale: 'css', clip: { x: 0, y: top, width, height: tall } });
          raw.push(...(await page.evaluate(contrast, { picture: shot.toString('base64'), top, height: tall, items })).map((f) => ({ ...f, at: width })));
        }
      } finally { await page.evaluate(hideWords, false); }
      if (width === PHONE[0]) {
        if (got.covered) notes.push(`${got.covered} pieces of text were covered or out of view, so their contrast wasn’t measured.`);
        if (got.frames) notes.push(`${got.frames} embedded frame(s), such as a map or a video, weren’t measured inside.`);
        if (got.sealed) notes.push(`${got.sealed} sealed part(s) (shadow DOM) weren’t measured inside.`);
      }
    }
    await page.emulateMedia({ reducedMotion: 'reduce' });
    const moving = await page.evaluate(stillMoves);
    if (moving.length) raw.push({ rule: 'Movement that’s quick', where: moving.slice(0, 6).join(', '), got: 'still moves when someone has asked for less movement', like: 'reduced', at: 'any' });
  } finally {
    await page.emulateMedia({ reducedMotion: null });
    if (before) await page.setViewportSize(before);
    await page.evaluate(([x, y]) => scrollTo({ left: x, top: y, behavior: 'instant' }), scroll);
  }

  // One line for each fault, however many times it turns up
  const rules = {};
  for (const f of raw) {
    const list = rules[f.rule] = rules[f.rule] || [], same = list.find((g) => g.like === f.like);
    if (!same) list.push({ where: f.where, got: f.got, at: [f.at], times: { [f.at]: 1 }, like: f.like, ...(f.maybe && { maybe: f.maybe }) });
    else { same.times[f.at] = (same.times[f.at] || 0) + 1; if (!same.at.includes(f.at)) same.at.push(f.at); }
  }
  for (const list of Object.values(rules)) {
    for (const f of list) { f.times = Math.max(...Object.values(f.times)); delete f.like; }
    if (list.length > 12) list.splice(12, Infinity, { more: list.length - 12 });
  }
  const measured = ['Text big enough to read', 'Text that stands out', 'Lines that aren’t too wide', 'Paragraphs that start at the same edge', 'Loose paragraphs, tight headlines', 'Prices that line up',
    'Two fonts at most', 'Words you can read on any photo', 'No gray text on a colored background', 'Gaps from one short list', 'Photos cropped, never stretched', 'Smaller corners inside bigger ones',
    'Buttons a thumb can hit', 'Labels that stay put', 'A word with every icon', 'Nothing scrolls sideways', 'Nothing jumps while it loads', 'Movement that’s quick'];
  // Rules it can only see part of never count as "nothing found"
  const drawn = 'only real text. Look at words drawn as a picture yourself';
  const partly = { 'Text that stands out': drawn, 'Words you can read on any photo': drawn,
    'Movement that’s quick': 'only movement set in the styles. Time anything the page’s own code moves yourself' };
  return { address: page.url(), widths: [PHONE[0], DESK[0], SMALLEST[0]], short: rules, nothingFound: measured.filter((r) => !rules[r] && !partly[r]), partlyChecked: partly, notes };
}
