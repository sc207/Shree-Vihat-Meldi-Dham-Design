const { chromium } = require('playwright');
const O = __dirname + '/';
(async () => {
  const br = await chromium.launch();
  const page = await br.newPage({ viewport: { width: 1560, height: 1000 }, deviceScaleFactor: 1 });
  const errs = []; page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type()==='error') errs.push(m.text()); });
  await page.goto('file://' + O + '../rev5-design.html'); await page.waitForTimeout(2500);
  const res = await page.evaluate(() => [...document.querySelectorAll('.board')].map(b => {
    const id = b.closest('.item').id, R = b.getBoundingClientRect(), out = [], tiny = new Set(), small = new Set();
    b.querySelectorAll('*').forEach(e => {
      const r = e.getBoundingClientRect(); if (!r.width) return;
      if (r.right > R.right + 1 && getComputedStyle(e).position !== 'absolute') out.push((e.className&&e.className.baseVal===undefined?e.className:e.tagName) + ':' + Math.round(r.right - R.right));
      if (!e.children.length && e.textContent.trim()) { const fs = parseFloat(getComputedStyle(e).fontSize); if (fs < 12) tiny.add((e.className||e.tagName) + ':' + fs); }
      // clipped text (ellipsis is allowed, plain overflow not)
      if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflowX === 'hidden' && getComputedStyle(e).textOverflow !== 'ellipsis' && !e.classList.contains('board') && !e.classList.contains('main') && !e.classList.contains('content') && !e.classList.contains('sb') && !e.classList.contains('fest')) small.add('clip:' + (e.className||e.tagName));
    });
    // content that falls below the board bottom inside .content/.pbody (hidden overflow)
    const c = b.querySelector('.content,.pbody'); const below = c ? Math.max(0, c.scrollHeight - c.clientHeight) : 0;
    return { id, w: Math.round(R.width), h: Math.round(R.height), out: [...new Set(out)].slice(0, 6), tiny: [...tiny].slice(0, 6), clip: [...small].slice(0, 6), below };
  }));
  for (const r of res) console.log(r.id, r.w + 'x' + r.h, 'below:' + r.below, r.out.length ? 'OUT ' + r.out.join(',') : '', r.tiny.length ? 'TINY ' + r.tiny.join(',') : '', r.clip.length ? r.clip.join(',') : '');
  console.log('errors', errs.length, errs.slice(0, 3));
  const boards = await page.$$('.board');
  for (let i = 0; i < boards.length; i++) { const id = await boards[i].evaluate(b => b.closest('.item').id); await boards[i].screenshot({ path: O + 'shot-' + id + '.png' }); }
  await br.close();
})();
