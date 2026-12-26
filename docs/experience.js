'use strict';

// MONOGRAPH is typeset in each HTML document so every chapter survives without JS.
(() => {
  const find = (s, root = document) => root.querySelector(s);
  const all = (s, root = document) => [...root.querySelectorAll(s)];
  const MONOGRAPH = all('.tab').map(tab => ({
    tab,
    section: document.getElementById(tab.hash.slice(1)),
    title: tab.textContent.trim()
  }));
  const spread = find('.spread');
  const tabs = find('.tabs');
  const next = find('.next');
  const language = find('#language');
  const film = find('#watch');
  const filmPage = film.getAttribute('href');
  const alternate = language.getAttribute('href');
  const announcement = find('#announcement');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const clients = ['codex','claude','opencode'];
  const panels = all('[data-panel]').map(panel => {
    const choices = all('[data-mode]', panel);
    const initial = choices.find(b => b.getAttribute('aria-pressed') === 'true');
    return {panel, choices, initial, selected: initial, chapter: '#' + panel.closest('section').id};
  });
  let client = Math.max(0, clients.indexOf(location.hash.split('/')[1]));
  let active = -1;
  let copyRequest = 0;
  let statusTimer;

  // A URL fragment carries the client choice between languages without a server query.
  function fragment({section}) {
    const chapter = '#' + section.id;
    const panel = panels.find(p => p.chapter === chapter);
    const mode = panel && panel.selected !== panel.initial ? '/' + panel.selected.dataset.mode : '';
    return chapter + (client || mode ? '/' + clients[client] : '') + mode;
  }
  function syncLinks(index) {
    const here = MONOGRAPH[index];
    const after = MONOGRAPH[(index + 1) % MONOGRAPH.length];
    language.setAttribute('href', alternate + (index === 0 && !client ? '' : fragment(here)));
    MONOGRAPH.forEach(page => page.tab.setAttribute('href', fragment(page)));
    next.setAttribute('href', fragment(after));
    film.setAttribute('href', filmPage + (client ? '#' + clients[client] : ''));
  }

  // Three small engravings share the cover's line, point and circumference.
  function mark(parent, name, attributes) {
    const shape = document.createElementNS('http://www.w3.org/2000/svg', name);
    for (const [key, value] of Object.entries(attributes)) shape.setAttribute(key, value);
    parent.append(shape);
  }
  function engrave() {
    const [stack, split, core] = all('.diagram');
    const orange = '#f35127';
    const paper = '#f8f7f1';
    const path = (svg, d, attrs = {}) => mark(svg, 'path', {d, ...attrs});
    const dot = (svg, cx, cy, r, fill = orange) => mark(svg, 'circle', {cx, cy, r, fill, stroke: 'none'});
    for (let i = 5; i >= 0; i--) {
      const y = 6 + i * 6;
      path(stack, `M54 ${y}l41 17-41 17-41-17Z`, {fill:paper, opacity:1-i*.09});
    }
    dot(stack,54,23,5.2);
    for (let i = -5; i <= 5; i++) {
      path(split, `M12 38C47 38 49 ${38+i*5.4} 92 ${38+i*5.4}`, {opacity:.56});
    }
    path(split, 'M12 38C47 38 49 11 92 11', {stroke:orange,'stroke-width':3});
    path(split,'M83 5l16 6-16 6 4-6Z', {fill:orange,stroke:'none'});
    dot(split,12,38,5.2);
    for (let i = 0; i < 12; i++) {
      mark(core,'ellipse',{cx:55,cy:38,rx:39-i*.76,ry:12+i*.92,
        transform:`rotate(${-36+i*6} 55 38)`, opacity:.78});
    }
    dot(core,55,38,5.2);

    // At the last instruction the bundle unwinds into the full stop of the coda.
    const trace = find('#last-trace');
    for (let i=0; i<46; i++) {
      const t=i/45;
      path(trace, `M-315 ${83+320*t} C-90 ${136+380*t} 70 ${-110+764*t} 232 ${271+17*t} S 416 274 541 274`,
        {stroke:'#f1e4c8','stroke-width':1.5,opacity:.25+t*.68});
    }
    const route = 'M-315 412C-90 17 49 600 232 273S416 274 541 274H657';
    path(trace,route,{stroke:'#161614','stroke-width':23});
    path(trace,route,{stroke:'#ff592e','stroke-width':8});
    dot(trace,657,274,15,'#ff592e');
  }

  function indexAtLocation() {
    return Math.max(0, MONOGRAPH.findIndex(({section}) => '#' + section.id === location.hash.split('/')[0]));
  }
  function show(tabIndex, focus = false) {
    if (active !== tabIndex) clearFeedback();
    const {tab} = MONOGRAPH[tabIndex];
    const nextIndex = (tabIndex + 1) % MONOGRAPH.length;
    MONOGRAPH.forEach(({tab,section},i) => {
      const selected = i === tabIndex;
      tab.setAttribute('aria-selected', String(selected));
      tab.tabIndex = selected ? 0 : -1;
      section.hidden = !selected;
    });
    syncLinks(tabIndex);
    find('span',next).textContent = MONOGRAPH[nextIndex].title;
    next.classList.toggle('restart', nextIndex === 0);
    spread.dataset.chapter = MONOGRAPH[tabIndex].section.id;
    if (typeof illustration === 'function') illustration(tabIndex, false);
    if (focus) {
      tab.focus({preventScroll:true});
      const top = find('main').getBoundingClientRect().top;
      if (top < 0) window.scrollTo(0, window.scrollY + top);
    }
    active = tabIndex;
  }
  function visit(i) {
    if (i !== active) {
      try { history.pushState(null,'',fragment(MONOGRAPH[i])); }
      catch { location.hash = fragment(MONOGRAPH[i]); }
    }
    show(i,true);
  }
  const plainClick = e => e.button===0 && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey;
  tabs.setAttribute('role','tablist');
  MONOGRAPH.forEach(({tab,section},i) => {
    tab.setAttribute('role','tab');
    tab.setAttribute('aria-controls',section.id);
    section.setAttribute('role','tabpanel');
    section.setAttribute('aria-labelledby',tab.id);
    section.tabIndex = 0;
    tab.addEventListener('click',e => {
      if (!plainClick(e)) return;
      e.preventDefault();
      visit(i);
    });
    tab.addEventListener('keydown',e => {
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const count = MONOGRAPH.length;
      const keys = {ArrowRight:(i+1)%count, ArrowLeft:(i+count-1)%count, Home:0, End:count-1,' ':i};
      if (!Object.hasOwn(keys,e.key)) return;
      e.preventDefault();
      visit(keys[e.key]);
    });
  });
  next.addEventListener('click', e => {
    if (!plainClick(e)) return;
    e.preventDefault();
    visit((active+1)%MONOGRAPH.length);
    window.scrollTo(0,0);
  });
  find('.skip').addEventListener('click', e => {
    if (!plainClick(e)) return;
    e.preventDefault();
    MONOGRAPH[active].section.focus();
  });
  next.hidden = false;
  function restore() {
    const i = indexAtLocation();
    const requested = Math.max(0, clients.indexOf(location.hash.split('/')[1]));
    restoreMode();
    if (active !== i) show(i,true);
    chooseClient(requested, false);
  }
  addEventListener('popstate',restore);
  addEventListener('hashchange',restore);

  // Invalidate stale clipboard results when the user switches command or chapter.
  function clearFeedback() {
    copyRequest++;
    clearTimeout(statusTimer);
    announcement.textContent = '';
    announcement.classList.add('sr-only');
    for (const btn of all('.copy-btn.copied')) {
      btn.classList.remove('copied');
      find('span',btn).textContent=announcement.dataset.copy;
    }
  }
  function updateLinks(replace) {
    if (active < 0) return;
    syncLinks(active);
    if (replace) {
      const current = fragment(MONOGRAPH[active]);
      try { history.replaceState(null,'',current); }
      catch { location.hash = current; }
    }
  }
  function chooseClient(index,replace = true) {
    clearFeedback();
    client = index;
    all('[data-client]').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.client===index)));
    all('[data-host]').forEach(p=>{p.hidden = +p.dataset.host !== index;});
    all('[data-panel="request"] .copy-text code').forEach(node => {
      node.textContent = ['$breakout','/breakout','@breakout'][index];
    });
    updateLinks(replace);
  }
  function chooseMode(group, choice, replace = true) {
    clearFeedback();
    group.selected = choice;
    for (const button of group.choices) {
      const id = button.getAttribute('aria-controls');
      const on = button === choice;
      button.setAttribute('aria-pressed',String(on));
      document.getElementById(id).hidden = !on;
      if (on) find('[data-copy]',group.panel).dataset.copy = id;
    }
    updateLinks(replace);
  }
  function restoreMode() {
    const [chapter,,mode] = location.hash.split('/');
    const group = panels.find(p => p.chapter === chapter);
    if (group) chooseMode(group, group.choices.find(b => b.dataset.mode === mode) || group.initial, false);
  }
  for (const group of panels) {
    find('.modes',group.panel).hidden = false;
    for (const choice of group.choices) choice.addEventListener('click',()=>chooseMode(group,choice));
    chooseMode(group,group.initial,false);
  }
  restoreMode();
  all('.client-picker').forEach(picker=>{
    picker.hidden=false;
    all('button',picker).forEach(b=>b.addEventListener('click',()=>chooseClient(+b.dataset.client)));
  });
  chooseClient(client);

  function notify(message,manual = false) {
    clearTimeout(statusTimer);
    announcement.classList.toggle('sr-only',!manual);
    announcement.textContent=message;
    statusTimer=setTimeout(clearFeedback,manual?5000:1900);
  }
  function selectText(node) {
    const details = node.closest('details');
    if (details) details.open = true;
    const range=document.createRange();
    range.selectNodeContents(node);
    const selection=window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    if (node.getBoundingClientRect().top > innerHeight - 60) {
      node.scrollIntoView({block:'start',behavior:reduced.matches?'instant':'smooth'});
    }
    notify(announcement.dataset.manual,true);
  }
  all('button[data-copy]').forEach(b=>{
    b.hidden=false;
    b.addEventListener('click',async()=>{
      clearFeedback();
      const request = copyRequest;
      const node = document.getElementById(b.dataset.copy);
      try {
        await navigator.clipboard.writeText(node.textContent);
      } catch {
        if (request === copyRequest) selectText(node);
        return;
      }
      if (request !== copyRequest) return;
      notify(announcement.dataset.copied);
      b.classList.add('copied');
      find('span',b).textContent=announcement.dataset.copied;
    });
  });

  engrave();
  show(indexAtLocation());
  document.documentElement.classList.add('interactive');
})();
