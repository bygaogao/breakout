'use strict';

(() => {
  const byId = id => document.getElementById(id);
  const player = byId('player');
  const video = byId('film');
  const gate = byId('gate');
  const play = byId('play');
  const seek = byId('seek');
  const sound = byId('sound');
  const cc = byId('cc');
  const full = byId('full');
  const caption = byId('subtitle');
  const problem = byId('problem');
  const language = byId('language');
  const alternate = language.getAttribute('href');
  const scenes = [...document.querySelectorAll('[data-at]')];
  const portrait = matchMedia(gate.querySelector('source').media);
  const zh = document.documentElement.lang === 'zh-CN';
  const track = video.textTracks[zh ? 1 : 0];
  const overlay = gate.getAttribute('aria-label');
  const duration = 45;
  const clamp = t => Math.min(duration, Math.max(0, Number(t) || 0));
  const selected = ['#claude', '#opencode'].includes(location.hash) ? location.hash : '';
  const timeOf = t => '00:' + String(Math.floor(clamp(t))).padStart(2,'0');
  let started = false;
  let pendingSeek = null;
  let currentScene = -1;
  let ccOn = !zh;

  // Keep the command selected in the guide, even across a language change.
  if (selected) {
    for (const link of document.querySelectorAll('#try,.brand,.guide')) {
      link.hash = '#summon/' + selected.slice(1);
    }
  }

  function choosePrint() {
    // Do not spend a second download or restart playback on rotation.
    if (started) return;
    const file = portrait.matches ? 'film-portrait.mp4' : 'film.mp4';
    if (video.getAttribute('src') !== file) video.src = file;
    problem.querySelector('a').href = file;
    player.classList.toggle('portrait', portrait.matches);
  }

  function updateCue() {
    const native = video.webkitDisplayingFullscreen;
    caption.hidden = !ccOn || !started || native || video.ended || !problem.hidden;
    caption.textContent = track?.activeCues?.[0]?.text || '';
  }
  function setCaptions() {
    if (!track) return;
    track.mode = ccOn ? (video.webkitDisplayingFullscreen ? 'showing' : 'hidden') : 'disabled';
    cc.setAttribute('aria-pressed', String(ccOn));
    updateCue();
  }
  function paintTime() {
    const t = clamp(video.currentTime);
    const display = timeOf(t);
    seek.value = t;
    seek.style.setProperty('--played', (t / duration * 100) + '%');
    seek.setAttribute('aria-valuetext', display + ' / 00:45');
    byId('now').textContent = display;
    const at = t > 0 && t < duration ? '?at=' + t.toFixed(2) : '';
    language.setAttribute('href', alternate + at + selected);
    let i = 0;
    while (i + 1 < scenes.length && t >= Number(scenes[i + 1].dataset.at)) i++;
    if (i !== currentScene) {
      scenes[currentScene]?.removeAttribute('aria-current');
      scenes[i].setAttribute('aria-current', 'true');
      currentScene = i;
    }
    updateCue();
  }
  function playbackState() {
    const label = video.paused ? play.dataset.play : play.dataset.pause;
    play.setAttribute('aria-label', label);
    play.setAttribute('aria-pressed', String(!video.paused));
    play.title = label;
    document.body.classList.toggle('finished', video.ended);
    paintTime();
  }
  function reveal() {
    if (document.activeElement === gate) play.focus({preventScroll:true});
    gate.hidden = true;
    started = true;
    updateCue();
  }
  function fail() {
    problem.hidden = false;
    video.controls = true;
    byId('deck').hidden = true;
    gate.hidden = true;
    caption.hidden = true;
    if (track && ccOn) track.mode = 'showing';
  }
  async function start() {
    if (video.ended) video.currentTime = 0;
    try { await video.play(); }
    catch (e) {
      if (e.name === 'AbortError') return;
      if (e.name === 'NotAllowedError') {
        reveal();
        video.controls = true;
        return;
      }
      fail();
    }
  }
  function toggle() {
    if (video.paused) start();
    else {
      video.pause();
      playbackState();
    }
  }
  function jump(t) {
    const time = clamp(t);
    if (!video.readyState) {
      pendingSeek = time;
      // Seeking is an explicit user action, even on a previously unloaded video.
      video.preload = 'auto';
      if (video.networkState === HTMLMediaElement.NETWORK_EMPTY) video.load();
      return;
    }
    reveal();
    video.currentTime = time;
    paintTime();
  }

  if (!video.canPlayType('video/mp4')) {
    problem.hidden = false;
    return;
  }
  video.addEventListener('error', fail);
  choosePrint();
  portrait.addEventListener('change', choosePrint);
  video.controls = false;
  player.classList.add('custom');
  gate.hidden = byId('deck').hidden = byId('chapters').hidden = false;
  for (const item of video.textTracks) item.mode = 'disabled';
  if (!track) cc.hidden = true;
  track?.addEventListener('cuechange', updateCue);
  setCaptions();

  gate.addEventListener('click', start);
  play.addEventListener('click', toggle);
  video.addEventListener('click', () => { if (!video.controls) toggle(); });
  video.addEventListener('playing', reveal);
  video.addEventListener('loadedmetadata', () => {
    if (pendingSeek !== null) {
      jump(pendingSeek);
      pendingSeek = null;
    }
  });
  for (const type of ['loadedmetadata','timeupdate','seeked']) video.addEventListener(type, paintTime);
  for (const type of ['play','pause','ended']) video.addEventListener(type, playbackState);
  seek.addEventListener('input', () => jump(seek.value));
  cc.addEventListener('click', () => { ccOn = !ccOn; setCaptions(); });
  sound.addEventListener('click', () => { video.muted = !video.muted; });
  video.addEventListener('volumechange', () => {
    sound.setAttribute('aria-pressed', String(video.muted));
    gate.setAttribute('aria-label', video.muted ? play.dataset.play : overlay);
  });

  for (const b of scenes) b.addEventListener('click', () => {
    jump(b.dataset.at);
    start();
    const rect = player.getBoundingClientRect();
    if (rect.top < 0 || rect.bottom > innerHeight) {
      if (rect.bottom + scrollY <= innerHeight) window.scrollTo(0,0);
      else player.scrollIntoView({block:'start'});
    }
  });

  async function toggleFull() {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else if (player.requestFullscreen) await player.requestFullscreen();
      else if (video.webkitEnterFullscreen) video.webkitEnterFullscreen();
    } catch {
      if (video.webkitEnterFullscreen && video.readyState) video.webkitEnterFullscreen();
    }
  }
  if (!document.fullscreenEnabled && !video.webkitEnterFullscreen) full.hidden = true;
  full.addEventListener('click', toggleFull);
  document.addEventListener('fullscreenchange', () =>
    full.setAttribute('aria-pressed', String(document.fullscreenElement === player)));
  video.addEventListener('webkitbeginfullscreen', setCaptions);
  video.addEventListener('webkitendfullscreen', setCaptions);
  player.addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey || e.target === seek) return;
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
      e.preventDefault();
      jump(video.currentTime + (e.key === 'ArrowRight' ? 5 : -5));
    }
  });
  // A language link resumes on the same frame, paused until the viewer presses play.
  const at = clamp(new URLSearchParams(location.search).get('at'));
  if (at > 0 && at < duration) jump(at);
  playbackState();
})();
