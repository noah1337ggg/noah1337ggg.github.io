(() => {
  const $ = s => document.querySelector(s), clock = $('#clock'), pct = $('#pct'), bar = $('#bar');
  const tick = () => { if (clock) clock.textContent = new Date().toLocaleTimeString('pt-BR', { hour12: false }); };
  tick(); setInterval(tick, 1000);
  try { if ($('#tz')) $('#tz').textContent = '(' + Intl.DateTimeFormat().resolvedOptions().timeZone + ')'; } catch {}
  const progress = () => {
    const h = document.documentElement, max = h.scrollHeight - h.clientHeight, p = max > 0 ? Math.min(1, h.scrollTop / max) : 0;
    bar.style.transform = `scaleX(${p})`; if (pct) pct.textContent = Math.round(p * 100);
  };
  addEventListener('scroll', progress, { passive: true }); progress();
  const io = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && e.target.classList.add('in')));
  document.querySelectorAll('.rule').forEach(r => io.observe(r));
  $('#copy')?.addEventListener('click', async e => {
    try { await navigator.clipboard.writeText(location.href); e.target.textContent = 'Link copiado'; }
    catch { e.target.textContent = 'Copie pela barra de endereço'; }
  });
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches)
    import('https://cdn.jsdelivr.net/npm/locomotive-scroll@5.0.1/+esm')
      .then(m => new m.default({ lenisOptions: { anchors: true } })).catch(() => {});
})();
