// The Codon manual's theme switch and contents drawer (inlined at the end of every page, after RNAtwine's).
// The theme is the main site's: the same "cvfunk-theme" key, so a reader's choice holds on both.
(() => {
  const KEY = 'cvfunk-theme';
  const root = document.documentElement;
  const dark = matchMedia('(prefers-color-scheme: dark)');
  const isDark = () => (root.dataset.theme ? root.dataset.theme === 'dark' : dark.matches);
  const toggles = document.querySelectorAll('[data-theme-toggle]');
  const label = () => {
    const d = isDark();
    toggles.forEach((b) => {
      b.textContent = d ? 'Light' : 'Dark';
      b.setAttribute('aria-label', `Switch to the ${d ? 'light' : 'dark'} theme`);
    });
  };
  toggles.forEach((b) =>
    b.addEventListener('click', () => {
      const next = isDark() ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem(KEY, next); } catch {}
      label();
    }),
  );
  dark.addEventListener('change', label);
  label();

  // The contents drawer (narrow windows)
  const btn = document.querySelector('.cx-navbtn');
  const scrim = document.querySelector('.cx-scrim');
  const set = (open) => {
    document.body.classList.toggle('cx-nav-open', open);
    if (btn) btn.setAttribute('aria-expanded', String(open));
    if (scrim) scrim.hidden = !open;
  };
  btn?.addEventListener('click', () => set(!document.body.classList.contains('cx-nav-open')));
  scrim?.addEventListener('click', () => set(false));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
  document.querySelectorAll('.cx-rail a').forEach((a) => a.addEventListener('click', () => set(false)));
})();
