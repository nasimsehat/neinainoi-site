// Small enhancements. Every page works without this file.
(() => {
  // kit drawings: fit each to its own parts, then draw every visible one in a group at the
  // same scale (the largest that lets all of them fit), so lines are equally thick everywhere
  const fitDrawings = () => {
    const groups = new Map();
    // the shop shows one kit at a time: reveal the others for the measuring only, so all three share one scale
    const shut = [...document.querySelectorAll('[data-kit][hidden]')];
    shut.forEach((d) => { d.hidden = false; d.style.cssText += ';position:absolute;visibility:hidden'; });
    document.querySelectorAll('svg[data-fit]').forEach((s) => {
      const f = s.parentElement.getBoundingClientRect();
      if (!f.width || !f.height) return; // hidden: sized when it is shown
      s.removeAttribute('style');
      const g = s.getBBox(); const m = 1; // half a unit for the stroke, half of air
      const box = [g.x - m, g.y - m, g.width + 2 * m, g.height + 2 * m];
      s.setAttribute('viewBox', box.join(' '));
      const cs = getComputedStyle(s.parentElement);
      const fw = f.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      const fh = f.height - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
      const key = s.closest('.compare, .kitpick') || document.body;
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push([s, box[2], box[3], fw, fh]);
    });
    groups.forEach((list) => {
      // frames in a group are the same size; a hidden one measured out of flow reads smaller, so use the largest
      const fw = Math.max(...list.map((x) => x[3])); const fh = Math.max(...list.map((x) => x[4]));
      const unit = Math.min(...list.map(([, w, h]) => Math.min(fw / w, fh / h)));
      list.forEach(([s, w, h]) => { s.style.width = (w * unit) + 'px'; s.style.height = (h * unit) + 'px'; });
    });
    shut.forEach((d) => { d.hidden = true; d.style.position = ''; d.style.visibility = ''; });
  };
  fitDrawings();
  addEventListener('resize', () => { clearTimeout(fitDrawings.t); fitDrawings.t = setTimeout(fitDrawings, 150); });
  // the bag lives in this browser only until shopify is connected at launch
  const KEY = 'neinainoi-bag';
  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch { return []; } };
  const write = (bag) => { try { localStorage.setItem(KEY, JSON.stringify(bag)); } catch {} };
  const paint = () => {
    const bag = read();
    document.querySelectorAll('[data-bag]').forEach((n) => { n.textContent = bag.length; });
    const lines = document.querySelector('[data-lines]');
    if (lines) {
      lines.innerHTML = '';
      const items = bag.length ? bag : ['empty.'];
      items.forEach((name) => { const li = document.createElement('li'); li.innerHTML = '<span></span><span>[€ ]</span>'; li.firstChild.textContent = name; if (!bag.length) li.lastChild.remove(); lines.append(li); });
    }
  };
  document.querySelectorAll('[data-add]').forEach((b) => b.addEventListener('click', () => {
    write([...read(), b.dataset.add]); paint();
    const was = b.textContent; b.textContent = 'in the bag'; setTimeout(() => { b.textContent = was; }, 1400);
  }));
  document.querySelector('[data-clear]')?.addEventListener('click', () => { write([]); paint(); });
  paint();

  // pressed state for a group of chips
  const press = (group, on) => group.forEach((c) => c.setAttribute('aria-pressed', String(c === on)));

  // worlds: same look, five worlds
  const stage = document.querySelector('[data-stage]');
  if (stage) {
    const worlds = [...stage.querySelectorAll('[data-world]')];
    const looks = [...stage.querySelectorAll('[data-look]')];
    const photo = stage.querySelector('[data-photo]');
    const setWorld = (btn) => {
      worlds.forEach((w) => stage.classList.remove('w-' + w.dataset.world));
      stage.classList.add('w-' + btn.dataset.world);
      stage.querySelector('[data-wname]').textContent = btn.dataset.world;
      stage.querySelector('[data-says]').textContent = btn.title;
      press(worlds, btn);
    };
    worlds.forEach((b) => b.addEventListener('click', () => setWorld(b)));
    looks.forEach((b) => b.addEventListener('click', () => { photo.src = b.dataset.look; photo.alt = b.dataset.alt; press(looks, b); }));
    const start = worlds.find((w) => '#' + w.dataset.world === location.hash);
    if (start) setWorld(start);
  }

  // worlds: pick a look, the six ways relabel for it
  const wl = [...document.querySelectorAll('[data-waylook]')];
  wl.forEach((b) => b.addEventListener('click', () => {
    document.querySelectorAll('[data-wl]').forEach((n) => { n.textContent = b.dataset.waylook; });
    press(wl, b);
  }));

  // the wall: filter by how it is worn; the address can carry one way (#on-skin)
  const filters = [...document.querySelectorAll('[data-filter]')];
  const filterBy = (b) => {
    document.querySelectorAll('.wall figure').forEach((f) => { f.hidden = b.dataset.filter !== 'all' && f.dataset.way !== b.dataset.filter; });
    press(filters, b);
  };
  filters.forEach((b) => b.addEventListener('click', () => filterBy(b)));
  const wayHash = filters.find((b) => '#' + b.dataset.filter === location.hash);
  if (wayHash) filterBy(wayHash);

  // shop: kit sizes
  const sizes = [...document.querySelectorAll('[data-size]')];
  const showKit = (size) => {
    document.querySelectorAll('[data-kit]').forEach((d) => { d.hidden = d.dataset.kit !== size; });
    press(sizes, sizes.find((s) => s.dataset.size === size));
    fitDrawings();
  };
  sizes.forEach((b) => b.addEventListener('click', () => showKit(b.dataset.size)));
  const kitHash = location.hash.match(/^#kit-(s|m|l)$/);
  if (kitHash && sizes.length) showKit(kitHash[1]);

  // signup, as on the holding page
  const f = document.querySelector('.signup');
  const done = document.querySelector('.done');
  f?.addEventListener('submit', async (ev) => {
    ev.preventDefault();
    const res = await fetch(f.action, { method: 'POST', body: new FormData(f), headers: { accept: 'application/json' } }).catch(() => null);
    if (res && res.ok) { f.hidden = true; done.textContent = 'thank you. you are on the list.'; } else { done.textContent = 'that did not work. try again.'; }
    done.hidden = false;
  });

  // which one are you: each word shows how it is worn, the photograph opens the wall at that word
  const photo = document.querySelector('[data-way-photo]');
  document.querySelectorAll('[data-way-pick]').forEach((b) => {
    const pick = () => {
      document.querySelectorAll('[data-way-pick]').forEach((o) => o.setAttribute('aria-pressed', o === b ? 'true' : 'false'));
      const img = photo.querySelector('img'), w = b.textContent;
      img.src = b.dataset.img; img.alt = `a look, worn ${w}`;
      photo.querySelector('span').textContent = `no. ${b.dataset.no}, ${w}`; photo.href = `wall.html#${b.dataset.wayPick}`;
    };
    b.addEventListener('mouseenter', pick); b.addEventListener('focus', pick); b.addEventListener('click', pick);
  });

  // the seal follows the page once the first screen has passed; it takes you back to the top
  const top = document.querySelector('.totop');
  if (top) {
    const show = () => { top.hidden = scrollY < innerHeight * 0.8; };
    addEventListener('scroll', show, { passive: true }); show();
    top.addEventListener('click', (ev) => { ev.preventDefault(); scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); });
  }

  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('video[autoplay]').forEach((v) => { v.removeAttribute('autoplay'); v.pause(); v.controls = true; });
  }
})();
