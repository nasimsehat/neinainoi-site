// Small enhancements. Every page works without this file.
(() => {
  // fit each kit drawing to its own parts: half a unit for the stroke, half a unit of air
  document.querySelectorAll('svg[data-fit]').forEach((s) => {
    const g = s.getBBox(); const m = 0.5 + 0.5;
    s.setAttribute('viewBox', [g.x - m, g.y - m, g.width + 2 * m, g.height + 2 * m].join(' '));
  });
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

  // the wall: filter by world
  const filters = [...document.querySelectorAll('[data-filter]')];
  filters.forEach((b) => b.addEventListener('click', () => {
    document.querySelectorAll('.wall figure').forEach((f) => { f.hidden = b.dataset.filter !== 'all' && f.dataset.world !== b.dataset.filter; });
    press(filters, b);
  }));

  // shop: kit sizes
  const sizes = [...document.querySelectorAll('[data-size]')];
  const showKit = (size) => {
    document.querySelectorAll('[data-kit]').forEach((d) => { d.hidden = d.dataset.kit !== size; });
    press(sizes, sizes.find((s) => s.dataset.size === size));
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

  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('video[autoplay]').forEach((v) => { v.removeAttribute('autoplay'); v.pause(); v.controls = true; });
  }
})();
