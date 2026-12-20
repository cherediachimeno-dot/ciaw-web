(() => {
  const $ = id => document.getElementById(id);
  const root = document.documentElement;
  const mobile = matchMedia('(max-width: 1330px)');
  function menu(open) {
    $('sections').hidden = mobile.matches && !open;
    $('toggle').hidden = !mobile.matches;
    $('toggle').setAttribute('aria-expanded', String(open));
  }
  menu(false);
  mobile.addEventListener('change', () => menu(false));
  $('toggle').onclick = () => menu($('sections').hidden);
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && mobile.matches && !$('sections').hidden) {
      menu(false);
      $('toggle').focus();
    }
  });
  document.addEventListener('click', e => {
    if (!e.target.closest('#toggle')) menu(false);
  });
  document.addEventListener('focusin', e => {
    if (!e.target.closest('.rail')) menu(false);
  });
  const boxes = [...$('prefs').querySelectorAll('input')];
  const storageKey = 'ciaw-reading';
  const apply = () => {
    boxes.forEach(b => root.classList.toggle(b.value, b.checked));
    const selected = boxes.filter(b => b.checked).map(b => b.value);
    try {
      if (selected.length) localStorage.setItem(storageKey,JSON.stringify(selected));
      else localStorage.removeItem(storageKey);
    } catch {}
  };
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) || '[]');
    boxes.forEach(b => b.checked = saved.includes(b.value));
  } catch {}
  apply();
  $('read').hidden = false;
  $('read').onclick = () => $('prefs').showModal();
  $('prefs').onchange = apply;
  $('reset').onclick = () => { boxes.forEach(b => b.checked = false); apply(); };

  document.querySelectorAll('.filters').forEach(panel => {
    const items = [...panel.nextElementSibling.querySelectorAll('[data-tags]')];
    const tags = items.map(el => el.dataset.tags.split('|').map(v => v.split(';')));
    const selects = [...panel.querySelectorAll('select')];
    function update() {
      items.forEach((item,i) => item.hidden = !selects.every((s,j) => !s.value || tags[i][j].includes(s.value)));
      panel.querySelector('output').textContent = items.filter(i => !i.hidden).length + ' / ' + items.length;
    }
    selects.forEach((s,j) => {
      const values = new Set(tags.flatMap(t => t[j]).filter(Boolean));
      values.forEach(v => s.add(new Option(v,v)));
      s.onchange = update;
    });
    panel.querySelector('button').onclick = () => { selects.forEach(s => s.value = ''); update(); };
    panel.hidden = false;
    update();
  });

  // Preserve old homepage bookmarks after moving their sections.
  if (document.body.classList.contains('page-index')) {
    const routes = {about:'assets/about', people:'assets/people', contact:'assets/collaborate',
      events:'assets/events', neurodiversity:'assets/neurodiversity', journal:'assets/journal',
      'game-studies':'game-studies','teaching-resources':'resources', archeion:'assets/about'};
    function follow() {
      const id = location.hash.slice(1);
      if (Object.hasOwn(routes,id)) location.replace(routes[id]+(root.lang==='en'?'':'-'+root.lang)+'.html'+(id==='archeion'?'#archeion':''));
    }
    follow();
    window.addEventListener('hashchange',follow);
  }
})();
