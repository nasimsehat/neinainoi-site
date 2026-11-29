// The Field: drag nei, nai and noi onto a grid and join them.
// A build is a list of placed parts {p, x, y, r}: part, position in units of w, rotation in degrees.
// Snapping is geometric: positions land on a half-unit grid, and two snap points join where they coincide.
// The same build serialises to the address (#b-...) so it can be shared and reopened.
(() => {
  const PARTS = window.NNN_PARTS; // stand-in centrelines, written by build.py from the one source
  const LETTER = { nei: 'i', nai: 'u', noi: 'y' };
  const FROM_LETTER = { i: 'nei', u: 'nai', y: 'noi' };
  const NS = 'http://www.w3.org/2000/svg';

  // build <-> code. each part: letter, quarter turns, x and y as two base-36 digits on the half-unit grid
  const enc = (n) => (n * 2 + 600).toString(36).padStart(2, '0');
  const dec = (s) => (parseInt(s, 36) - 600) / 2;
  const toCode = (build) => 'b-' + build.map((q) => LETTER[q.p] + ((q.r / 90) & 3) + enc(q.x) + enc(q.y)).join('');
  const fromCode = (code) => {
    const m = /^b-((?:[iuy][0-3][0-9a-z]{4})+)$/.exec(code || '');
    if (!m) return null;
    return m[1].match(/.{6}/g).map((s) => ({ p: FROM_LETTER[s[0]], r: +s[1] * 90, x: dec(s.slice(2, 4)), y: dec(s.slice(4, 6)) }));
  };
  window.NNN_CODE = { toCode, fromCode };

  // snap points of a part in its own frame: along the centreline at pitch w, inset w/2 from each end
  const snapCache = {};
  const localSnaps = (p) => {
    if (snapCache[p]) return snapCache[p];
    const pts = [];
    PARTS[p].split(/(?=M)/).forEach((d) => {
      const el = document.createElementNS(NS, 'path'); el.setAttribute('d', d);
      const svg = document.createElementNS(NS, 'svg'); svg.style.cssText = 'position:absolute;width:0;height:0'; svg.append(el); document.body.append(svg);
      const L = el.getTotalLength();
      for (let s = 0.5; s <= L - 0.49; s += 1) { const q = el.getPointAtLength(s); pts.push([q.x, q.y - 3]); }
      svg.remove();
    });
    return (snapCache[p] = pts);
  };
  const worldSnaps = (q) => {
    const a = (q.r * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a);
    return localSnaps(q.p).map(([x, y]) => [q.x + x * c - y * s, q.y + x * s + y * c]);
  };

  function mount(root) {
    const mini = root.hasAttribute('data-mini');
    const W = mini ? 22 : 26, H = mini ? 13 : 16;
    const svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('viewBox', `${-W / 2} ${-H / 2} ${W} ${H}`);
    svg.setAttribute('class', 'field-svg'); svg.setAttribute('role', 'application');
    svg.setAttribute('aria-label', 'the field. drag parts to join them. arrow keys move, r turns, delete removes.');
    const grid = document.createElementNS(NS, 'g'); grid.setAttribute('class', 'field-grid');
    for (let x = Math.ceil(-W / 2); x <= W / 2; x++) for (let y = Math.ceil(-H / 2); y <= H / 2; y++) {
      const c = document.createElementNS(NS, 'circle'); c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('r', 0.05); grid.append(c);
    }
    const layer = document.createElementNS(NS, 'g');
    const joins = document.createElementNS(NS, 'g'); joins.setAttribute('class', 'field-joins');
    svg.append(grid, layer, joins);
    root.querySelector('.field-stage').append(svg);

    let build = fromCode(root.dataset.start) || [];
    if (mini && build.length) { // centre the starting build in the small field
      const ys = build.flatMap((q) => [q.y - 3, q.y + 3]); const dy = -Math.round((Math.min(...ys) + Math.max(...ys)) / 2);
      build.forEach((q) => { q.y += dy; });
    }
    if (!mini) build = fromCode(location.hash.slice(1)) || build;
    let sel = -1;
    const out = (k) => root.querySelector(`[data-out="${k}"]`);

    const draw = () => {
      layer.replaceChildren(); joins.replaceChildren();
      build.forEach((q, i) => {
        const g = document.createElementNS(NS, 'g');
        g.setAttribute('class', 'fp' + (i === sel ? ' on' : '')); g.setAttribute('tabindex', '0');
        g.setAttribute('role', 'button'); g.setAttribute('aria-label', `${q.p} at ${q.x}, ${q.y}, turned ${q.r}`);
        g.setAttribute('transform', `translate(${q.x} ${q.y}) rotate(${q.r}) translate(0 -3)`);
        const hit = document.createElementNS(NS, 'path'); hit.setAttribute('d', PARTS[q.p]); hit.setAttribute('class', 'hit');
        const line = document.createElementNS(NS, 'path'); line.setAttribute('d', PARTS[q.p]); line.setAttribute('class', 'part');
        g.append(hit, line); g.dataset.i = i; layer.append(g);
      });
      // a join is two snap points from different parts in the same place
      const pts = build.map(worldSnaps); let n = 0;
      pts.forEach((a, i) => a.forEach(([x, y]) => pts.forEach((b, j) => {
        if (j <= i) return;
        if (b.some(([u, v]) => Math.hypot(u - x, v - y) < 0.3)) {
          const c = document.createElementNS(NS, 'circle'); c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('r', 0.16); joins.append(c); n++;
        }
      })));
      const count = (p) => build.filter((q) => q.p === p).length;
      ['nei', 'nai', 'noi'].forEach((p) => { const o = out(p); if (o) o.textContent = count(p); });
      if (out('total')) out('total').textContent = build.length;
      if (out('joins')) out('joins').textContent = n;
      const code = toCode(build);
      if (out('code')) out('code').textContent = build.length ? code : 'empty';
      if (!mini && build.length) history.replaceState(null, '', '#' + code);
      if (!mini && !build.length) history.replaceState(null, '', location.pathname);
    };

    const toWorld = (ev) => { const p = svg.createSVGPoint(); p.x = ev.clientX; p.y = ev.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()); };
    const snap = (v) => Math.round(v * 2) / 2;
    let drag = null;
    layer.addEventListener('pointerdown', (ev) => {
      const g = ev.target.closest('.fp'); if (!g) return;
      const was = sel === +g.dataset.i; // tapping a part that is already selected turns it
      sel = +g.dataset.i; const q = build[sel]; const w = toWorld(ev);
      drag = { dx: q.x - w.x, dy: q.y - w.y, moved: false, was }; svg.setPointerCapture(ev.pointerId); draw();
    });
    svg.addEventListener('pointermove', (ev) => {
      if (!drag || sel < 0) return; const w = toWorld(ev); const q = build[sel];
      const nx = snap(w.x + drag.dx), ny = snap(w.y + drag.dy);
      if (nx !== q.x || ny !== q.y) { q.x = Math.max(-W / 2, Math.min(W / 2, nx)); q.y = Math.max(-H / 2, Math.min(H / 2, ny)); drag.moved = true; draw(); }
    });
    svg.addEventListener('pointerup', () => { if (drag && !drag.moved && drag.was && sel >= 0) { build[sel].r = (build[sel].r + 90) % 360; draw(); } drag = null; });
    svg.addEventListener('pointerdown', (ev) => { if (!ev.target.closest('.fp')) { sel = -1; draw(); } });
    root.addEventListener('keydown', (ev) => {
      const g = ev.target.closest('.fp'); if (!g) return; sel = +g.dataset.i; const q = build[sel];
      const k = ev.key; const step = ev.shiftKey ? 1 : 0.5;
      if (k === 'ArrowLeft') q.x -= step; else if (k === 'ArrowRight') q.x += step;
      else if (k === 'ArrowUp') q.y -= step; else if (k === 'ArrowDown') q.y += step;
      else if (k === 'r' || k === 'R') q.r = (q.r + 90) % 360;
      else if (k === 'Delete' || k === 'Backspace') { build.splice(sel, 1); sel = -1; }
      else return;
      ev.preventDefault(); draw(); layer.querySelector(`.fp[data-i="${sel}"]`)?.focus();
    });
    root.querySelectorAll('[data-addpart]').forEach((b) => b.addEventListener('click', () => {
      const k = build.length; build.push({ p: b.dataset.addpart, x: snap(((k % 5) - 2) * 3), y: snap(Math.floor(k / 5) * 2 - 2), r: 0 }); sel = build.length - 1; draw();
    }));
    root.querySelector('[data-turn]')?.addEventListener('click', () => { if (sel >= 0) { build[sel].r = (build[sel].r + 90) % 360; draw(); } });
    root.querySelector('[data-remove]')?.addEventListener('click', () => { if (sel >= 0) { build.splice(sel, 1); sel = -1; draw(); } });
    root.querySelector('[data-clear]')?.addEventListener('click', () => { build = []; sel = -1; draw(); });
    root.querySelector('[data-copy]')?.addEventListener('click', async (ev) => {
      const url = location.origin + location.pathname.replace(/[^/]*$/, '') + 'build.html#' + toCode(build);
      try { await navigator.clipboard.writeText(url); ev.target.textContent = 'link copied'; } catch { ev.target.textContent = 'copy from the address bar'; }
      setTimeout(() => { ev.target.textContent = 'copy link'; }, 1600);
    });
    if (!mini) addEventListener('hashchange', () => { const b = fromCode(location.hash.slice(1)); if (b) { build = b; sel = -1; draw(); } });
    draw();
  }
  document.querySelectorAll('[data-field]').forEach(mount);
})();
