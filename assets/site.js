// Shared by every public Checkerz page.
(() => {
  // Visitor counting: the GoatCounter site code. No cookies. Empty it to turn counting off.
  const COUNTER = 'checkerz';
  const area = location.pathname.split('/').filter(Boolean)[0] || 'money-pulse';
  const page = location.pathname.replace(/^\/|\/$/g, '').replace(/\//g, '-') || 'money-pulse';

  // Label links to the shop, so it's clear which page sent each visitor.
  const label = (e) => {
    const a = e.target.closest && e.target.closest('a[href]');
    if (!a || !/(^|\.)payhip\.com$|^shop\.checkerz\.co\.uk$/.test(a.hostname)) return;
    const u = new URL(a.href);
    if (!u.searchParams.has('utm_source')) {
      u.searchParams.set('utm_source', 'checkerz-site');
      u.searchParams.set('utm_medium', area);
      u.searchParams.set('utm_campaign', page);
      a.href = u.href;
    }
    if (e.type === 'click' && window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'shop-link-from-' + page, title: u.pathname, event: true });
  };
  ['pointerdown', 'click', 'auxclick'].forEach((t) => document.addEventListener(t, label, true));

  if (COUNTER && location.hostname !== 'localhost') {
    const s = document.createElement('script');
    s.async = true;
    s.src = 'https://gc.zgo.at/count.js';
    s.dataset.goatcounter = 'https://' + COUNTER + '.goatcounter.com/count';
    document.head.append(s);
    const n = document.createElement('p');
    n.style.cssText = 'margin:0;padding:0 16px 24px;text-align:center;font:400 12px/1.5 Montserrat,system-ui,sans-serif;color:#b2ab9c';
    n.innerHTML = 'We count visits with GoatCounter, without cookies, to see which pages help. <a href="https://www.goatcounter.com/help/privacy" style="color:#f3d98b">How it works</a>';
    document.body.append(n);
  }

  // Lesson pages: play button, copy button, and the same "watched" list the Academy uses.
  const play = document.querySelector('.play[data-yt]');
  if (play) {
    const wire = () => { play.querySelector('button').onclick = () => {
      const f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + play.dataset.yt + '?autoplay=1&rel=0';
      f.title = play.dataset.title;
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.allowFullscreen = true;
      play.replaceChildren(f);
      try {
        const seen = new Set(JSON.parse(localStorage.getItem('academy-seen') || '[]'));
        seen.add(play.dataset.id);
        localStorage.setItem('academy-seen', JSON.stringify([...seen]));
      } catch (e) {}
    }; };
    wire();
  }
  // On lesson pages the player is already there, so a click into it counts as watched.
  const watch = document.querySelector('.play[data-watch]');
  if (watch) addEventListener('blur', () => setTimeout(() => {
    if (document.activeElement !== watch.querySelector('iframe')) return;
    try {
      const seen = new Set(JSON.parse(localStorage.getItem('academy-seen') || '[]'));
      seen.add(watch.dataset.watch);
      localStorage.setItem('academy-seen', JSON.stringify([...seen]));
    } catch (e) {}
  }));
  const copy = document.getElementById('copy');
  if (copy) copy.onclick = async () => {
    const code = document.querySelector('.fx code');
    try { await navigator.clipboard.writeText(code.textContent); copy.textContent = 'Copied'; }
    catch (e) { getSelection().selectAllChildren(code); copy.textContent = 'Selected'; }
    setTimeout(() => { copy.textContent = 'Copy'; }, 1600);
  };
})();
