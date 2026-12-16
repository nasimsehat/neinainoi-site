// The Field: drag nei, nai and noi and join them where their buttons meet.
// A build is a list of placed parts {p, x, y, r}: part, foot position in units of w, rotation in 90 degree steps.
// Buttons sit on rows 2w apart, starting w/2 above the foot. A dragged part locks onto another part's button
// when one of its own buttons comes close; otherwise it settles so its buttons stay on the rows.
// The build serialises to a code (#b-...) so it can be shared and reopened.
(() => {
  const PARTS = window.NNN_PARTS, BUTTONS = window.NNN_BUTTONS; // written by build.py from the one source
  const LETTER = { nei: 'i', nai: 'u', noi: 'y' }, FROM = { i: 'nei', u: 'nai', y: 'noi' };
  const NS = 'http://www.w3.org/2000/svg';
  const LOCK = 0.7; // how close (in w) a button must come to lock onto another

  // code: per part a letter, quarter turns, then x and y in sixtieths of w as three base-36 digits each
  const enc = (n) => (Math.round(n * 60) + 23328).toString(36).padStart(3, '0');
  const dec = (s) => (parseInt(s, 36) - 23328) / 60;
  const toCode = (b) => 'b-' + b.map((q) => LETTER[q.p] + ((q.r / 90) & 3) + enc(q.x) + enc(q.y)).join('');
  const fromCode = (code) => {
    const m = /^b-((?:[iuy][0-3][0-9a-z]{6})+)$/.exec(code || '');
    return m ? m[1].match(/.{8}/g).map((s) => ({ p: FROM[s[0]], r: +s[1] * 90, x: dec(s.slice(2, 5)), y: dec(s.slice(5, 8)) })) : null;
  };

  const buttonsOf = (q) => {
    const a = (q.r * Math.PI) / 180, c = Math.round(Math.cos(a)), s = Math.round(Math.sin(a));
    return BUTTONS[q.p].map(([x, y]) => [q.x + x * c - y * s, q.y + x * s + y * c]);
  };
  const r2 = (v) => Math.round(v * 60) / 60;

  // where a dragged part comes to rest: on another part's button if one is near, else on the rows
  const settle = (build, i, x, y) => {
    const q = build[i]; const mine = buttonsOf({ ...q, x, y });
    let best = null;
    build.forEach((o, j) => { if (j === i) return; buttonsOf(o).forEach(([u, v]) => mine.forEach(([a, b]) => {
      const d = Math.hypot(u - a, v - b); if (d < LOCK && (!best || d < best.d)) best = { d, dx: u - a, dy: v - b };
    })); });
    if (best) return { x: r2(x + best.dx), y: r2(y + best.dy) };
    // rows run across for an upright part (buttons at y = -0.5 - 2k), down for a turned one
    const [bx, by] = mine[0];
    if (q.r % 180 === 0) { const off = by - (Math.round((by + 0.5) / 2) * 2 - 0.5); return { x: Math.round(x * 2) / 2, y: r2(y - off) }; }
    const off = bx - (Math.round((bx + 0.5) / 2) * 2 - 0.5); return { x: r2(x - off), y: Math.round(y * 2) / 2 };
  };

  function mount(root) {
    const W = 28, H = 18, TOP = -16.5; // the view, in w; the floor sits near the bottom
    const svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('viewBox', `${-W / 2} ${TOP} ${W} ${H}`);
    svg.setAttribute('class', 'field-svg'); svg.setAttribute('role', 'application');
    svg.setAttribute('aria-label', 'the field. drag parts to join them. arrow keys move, r turns, delete removes.');
    const photo = document.createElementNS(NS, 'image');
    photo.setAttribute('x', -W / 2); photo.setAttribute('y', TOP); photo.setAttribute('width', W); photo.setAttribute('height', H);
    photo.setAttribute('preserveAspectRatio', 'xMidYMid meet'); photo.setAttribute('class', 'field-photo');
    const grid = document.createElementNS(NS, 'g'); grid.setAttribute('class', 'field-grid');
    for (let y = -0.5; y > TOP; y -= 2) for (let x = Math.ceil(-W / 2); x <= W / 2; x++) {
      const c = document.createElementNS(NS, 'circle'); c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('r', 0.06); grid.append(c);
    }
    const layer = document.createElementNS(NS, 'g'), dots = document.createElementNS(NS, 'g');
    dots.setAttribute('class', 'field-buttons');
    // the piece (parts and their buttons) scales as one, about the middle of the floor
    const piece = document.createElementNS(NS, 'g'); piece.append(layer, dots);
    svg.append(photo, grid, piece);
    root.querySelector('.field-stage').prepend(svg);

    const home = root.hasAttribute('data-nohash');
    let build = (!home && fromCode(location.hash.slice(1))) || fromCode(root.dataset.start) || [];
    let sel = -1;
    const out = (k) => root.querySelector(`[data-out="${k}"]`);
    const KITS = (root.dataset.kits || '').split(',').filter(Boolean).map((s) => { const [k, n] = s.split(':'); return [k, +n]; });

    const draw = () => {
      layer.replaceChildren(); dots.replaceChildren();
      build.forEach((q, i) => {
        const g = document.createElementNS(NS, 'g');
        g.setAttribute('class', 'fp' + (i === sel ? ' on' : '')); g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button');
        g.setAttribute('aria-label', `${q.p}, turned ${q.r} degrees`); g.setAttribute('transform', `translate(${q.x} ${q.y}) rotate(${q.r})`);
        const s = document.createElementNS(NS, 'path'); s.setAttribute('d', PARTS[q.p]); s.setAttribute('class', 'part');
        // an invisible grab area around the whole part: a straight nei has no width of its own to catch
        const hit = document.createElementNS(NS, 'rect'); hit.setAttribute('class', 'hit');
        g.append(hit, s); g.dataset.i = i; layer.append(g);
        const bb = s.getBBox();
        hit.setAttribute('x', bb.x - 0.8); hit.setAttribute('y', bb.y - 0.3); hit.setAttribute('width', bb.width + 1.6); hit.setAttribute('height', bb.height + 0.6);
      });
      // every button, and the ones that meet another part's button
      const all = build.map(buttonsOf); let met = 0;
      all.forEach((bs, i) => bs.forEach(([x, y]) => {
        const hit = all.some((o, j) => j !== i && o.some(([u, v]) => Math.hypot(u - x, v - y) < 0.05));
        const c = document.createElementNS(NS, 'circle'); c.setAttribute('cx', x); c.setAttribute('cy', y);
        c.setAttribute('r', hit ? 0.2 : 0.12); if (hit) { c.setAttribute('class', 'met'); met++; } dots.append(c);
      }));
      ['nei', 'nai', 'noi'].forEach((p) => { const o = out(p); if (o) o.textContent = build.filter((q) => q.p === p).length; });
      // the smallest kit that holds this build: a kit has the same number of each part
      const most = Math.max(0, ...['nei', 'nai', 'noi'].map((p) => build.filter((q) => q.p === p).length));
      const fit = KITS.find(([, n]) => n >= most);
      if (out('kit')) out('kit').textContent = fit ? `you need kit ${fit[0]}` : `you need more than kit ${KITS[KITS.length - 1][0]}`;
      const code = toCode(build);
      if (!home) history.replaceState(null, '', build.length ? '#' + code : location.pathname);
      root.dataset.code = code;
    };

    const toWorld = (ev, el = layer) => { const p = svg.createSVGPoint(); p.x = ev.clientX; p.y = ev.clientY; return p.matrixTransform(el.getScreenCTM().inverse()); };
    let drag = null, pan = null;
    // your photo: its size and place under the piece; the piece: its size
    const ph = { s: 1, x: 0, y: 0 }; let pieceSize = 1;
    const placePhoto = () => {
      photo.setAttribute('width', W * ph.s); photo.setAttribute('height', H * ph.s);
      photo.setAttribute('x', ph.x - (W * ph.s) / 2); photo.setAttribute('y', TOP + H / 2 + ph.y - (H * ph.s) / 2);
      piece.setAttribute('transform', `scale(${pieceSize})`);
    };
    layer.addEventListener('pointerdown', (ev) => {
      const g = ev.target.closest('.fp'); if (!g) return;
      const was = sel === +g.dataset.i; sel = +g.dataset.i; const q = build[sel]; const w = toWorld(ev);
      drag = { dx: q.x - w.x, dy: q.y - w.y, moved: false, was }; svg.setPointerCapture(ev.pointerId); draw();
    });
    svg.addEventListener('pointermove', (ev) => {
      if (pan) { const w = toWorld(ev, svg); ph.x = pan.x + w.x - pan.wx; ph.y = pan.y + w.y - pan.wy; placePhoto(); return; }
      if (!drag || sel < 0) return; const w = toWorld(ev); const q = build[sel];
      const nx = w.x + drag.dx, ny = w.y + drag.dy;
      if (Math.hypot(nx - q.x, ny - q.y) > 0.15) { q.x = Math.max(-W / 2, Math.min(W / 2, nx)); q.y = Math.max(TOP + 1, Math.min(H + TOP, ny)); drag.moved = true; draw(); }
    });
    svg.addEventListener('pointerup', () => {
      if (drag && sel >= 0) {
        const q = build[sel];
        if (drag.moved) Object.assign(q, settle(build, sel, q.x, q.y));
        else if (drag.was) { q.r = (q.r + 90) % 360; Object.assign(q, settle(build, sel, q.x, q.y)); }
        draw();
      }
      drag = null; pan = null;
    });
    svg.addEventListener('pointerdown', (ev) => {
      if (ev.target.closest('.fp')) return;
      sel = -1; draw();
      // with a photo, dragging the empty board moves the photo under the piece
      if (root.classList.contains('has-photo')) { const w = toWorld(ev, svg); pan = { x: ph.x, y: ph.y, wx: w.x, wy: w.y }; svg.setPointerCapture(ev.pointerId); }
    });
    root.addEventListener('keydown', (ev) => {
      const g = ev.target.closest('.fp'); if (!g) return; sel = +g.dataset.i; const q = build[sel]; const k = ev.key;
      if (k === 'ArrowLeft') q.x -= 0.5; else if (k === 'ArrowRight') q.x += 0.5;
      else if (k === 'ArrowUp') q.y -= 2; else if (k === 'ArrowDown') q.y += 2;
      else if (k === 'r' || k === 'R') { q.r = (q.r + 90) % 360; Object.assign(q, settle(build, sel, q.x, q.y)); }
      else if (k === 'Delete' || k === 'Backspace') { build.splice(sel, 1); sel = -1; }
      else return;
      ev.preventDefault(); draw(); layer.querySelector(`.fp[data-i="${sel}"]`)?.focus();
    });
    root.querySelectorAll('[data-addpart]').forEach((b) => b.addEventListener('click', () => {
      b.classList.remove('flash'); void b.offsetWidth; b.classList.add('flash');
      // a new part arrives beside the build, never on top of it
      // first free place: right of the build on the floor, then anywhere on the floor, then a level up
      const box = (q) => { const bs = buttonsOf(q), xs = bs.map(([x]) => x), ys = bs.map(([, y]) => y);
        return [Math.min(...xs) - 0.5, Math.min(...ys) - 0.5, Math.max(...xs) + 0.5, Math.max(...ys) + 0.5]; };
      const taken = build.map(box); const p = b.dataset.addpart;
      const free = (x, y) => { const [l, t, r, d] = box({ p, x, y, r: 0 });
        return l >= -W / 2 + 0.5 && r <= W / 2 - 0.5 && t >= TOP + 0.5 && taken.every(([L, T, R, D]) => r + 1 <= L || l - 1 >= R || d + 1 <= T || t - 1 >= D); };
      const right = taken.length ? Math.max(...taken.map((k) => k[2])) : -W / 2;
      let at = null;
      for (let c = Math.ceil(right * 2) / 2; c <= W / 2 && !at; c += 0.5) if (free(c, 0)) at = [c, 0];
      for (let y = 0; y >= TOP && !at; y -= 2) for (let c = -W / 2; c <= W / 2 && !at; c += 0.5) if (free(c, y)) at = [c, y];
      if (!at) { // the board is full: it goes where it covers least, to be dragged from there
        let least = Infinity;
        for (let y = 0; y >= TOP; y -= 2) for (let c = -W / 2; c <= W / 2; c += 0.5) {
          const [l, tp, r, d] = box({ p, x: c, y, r: 0 }); if (l < -W / 2 || r > W / 2 || tp < TOP) continue;
          const cover = taken.reduce((s, [L, T, R, D]) => s + Math.max(0, Math.min(r, R) - Math.max(l, L)) * Math.max(0, Math.min(d, D) - Math.max(tp, T)), 0);
          if (cover < least) { least = cover; at = [c, y]; }
        }
      }
      const [x, y] = at || [0, 0];
      build.push({ p, x, y, r: 0 });
      sel = build.length - 1; Object.assign(build[sel], settle(build, sel, build[sel].x, build[sel].y)); draw();
    }));
    root.querySelector('[data-turn]')?.addEventListener('click', () => { if (sel >= 0) { const q = build[sel]; q.r = (q.r + 90) % 360; Object.assign(q, settle(build, sel, q.x, q.y)); draw(); } });
    root.querySelector('[data-remove]')?.addEventListener('click', () => { if (sel >= 0) { build.splice(sel, 1); sel = -1; draw(); } });
    root.querySelector('[data-clear]')?.addEventListener('click', () => { build = []; sel = -1; draw(); });

    // your photo behind the build. it stays in this browser: nothing is uploaded
    const input = root.querySelector('[data-photo-in]'), off = root.querySelector('[data-photo-off]');
    let photoData = '';
    const adjust = root.querySelector('[data-adjust]'), pieceIn = root.querySelector('[data-piece-size]'), photoIn = root.querySelector('[data-photo-size]');
    pieceIn?.addEventListener('input', () => { pieceSize = +pieceIn.value; placePhoto(); });
    photoIn?.addEventListener('input', () => { ph.s = +photoIn.value; placePhoto(); });
    input?.addEventListener('change', () => {
      const f = input.files[0]; if (!f) return; const rd = new FileReader();
      rd.onload = () => { photoData = rd.result; photo.setAttribute('href', photoData); root.classList.add('has-photo'); if (off) off.hidden = false; if (adjust) adjust.hidden = false; };
      rd.readAsDataURL(f);
    });
    off?.addEventListener('click', () => { photoData = ''; photo.removeAttribute('href'); root.classList.remove('has-photo'); off.hidden = true; input.value = '';
      Object.assign(ph, { s: 1, x: 0, y: 0 }); pieceSize = 1; if (pieceIn) pieceIn.value = 1; if (photoIn) photoIn.value = 1; placePhoto(); if (adjust) adjust.hidden = true; });

    // save the build, with the photo if there is one, as a picture
    root.querySelector('[data-save]')?.addEventListener('click', (ev) => {
      const btn = ev.currentTarget; const copy = svg.cloneNode(true);
      copy.setAttribute('width', 1680); copy.setAttribute('height', 1080);
      const style = document.createElementNS(NS, 'style');
      style.textContent = `.hit{fill:none;stroke:none}.part{fill:none;stroke:#0A0A0B;stroke-width:1;stroke-linecap:butt}.field-grid circle{fill:#0A0A0B;opacity:${photoData ? 0 : 0.3}}.field-buttons circle{fill:#EEF0F2}.field-buttons .met{fill:#2238D6}`;
      copy.prepend(style);
      const bg = document.createElementNS(NS, 'rect'); bg.setAttribute('x', -W / 2); bg.setAttribute('y', TOP); bg.setAttribute('width', W); bg.setAttribute('height', H); bg.setAttribute('fill', '#EEF0F2');
      copy.insertBefore(bg, copy.querySelector('image'));
      const img = new Image();
      img.onload = () => {
        const cv = document.createElement('canvas'); cv.width = 1680; cv.height = 1080; cv.getContext('2d').drawImage(img, 0, 0);
        cv.toBlob((blob) => {
          const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'neinainoi-' + toCode(build) + '.png'; a.click();
          btn.querySelector('.tip').textContent = 'saved'; btn.classList.add('done'); setTimeout(() => { btn.querySelector('.tip').textContent = 'save image'; btn.classList.remove('done'); }, 1600);
        });
      };
      img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(copy));
    });
    root.querySelector('[data-print]')?.addEventListener('click', () => {
      root.classList.add('print-me'); document.body.classList.add('printing-field');
      try { print(); } catch { /* some viewers block printing */ }
      setTimeout(() => { root.classList.remove('print-me'); document.body.classList.remove('printing-field'); }, 500);
    });
    root.querySelector('[data-copy]')?.addEventListener('click', async (ev) => {
      const btn = ev.currentTarget; const url = location.origin + location.pathname.replace(/[^/]*$/, '') + 'build.html#' + toCode(build);
      const tip = btn.querySelector('.tip');
      try { await navigator.clipboard.writeText(url); tip.textContent = 'link copied'; } catch { tip.textContent = 'copy failed'; }
      btn.classList.add('done'); setTimeout(() => { tip.textContent = 'copy link'; btn.classList.remove('done'); }, 1600);
    });
    if (!home) addEventListener('hashchange', () => { const b = fromCode(location.hash.slice(1)); if (b) { build = b; sel = -1; draw(); } });
    draw();
  }
  window.NNN_FIELD = { toCode, fromCode, buttonsOf, settle };
  document.querySelectorAll('[data-field]').forEach(mount);
})();
