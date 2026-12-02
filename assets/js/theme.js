(() => {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const progress = document.createElement('div');
  progress.className = 'reading-progress';
  progress.setAttribute('aria-hidden', 'true');
  document.body.append(progress);
  const topButton = document.createElement('button');
  topButton.className = 'back-top';
  topButton.type = 'button';
  topButton.textContent = 'Back to top';
  topButton.hidden = true;
  topButton.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: reduced.matches ? 'instant' : 'smooth' });
    const heading = document.querySelector('h1');
    if (heading) {
      heading.setAttribute('tabindex', '-1');
      heading.focus({ preventScroll: true });
      heading.addEventListener('blur', () => heading.removeAttribute('tabindex'), { once: true });
    }
  });
  document.body.append(topButton);
  let pending = false;
  const update = () => {
    const range = document.documentElement.scrollHeight - window.innerHeight;
    progress.style.transform = `scaleX(${range > 0 ? Math.min(1, Math.max(0, window.scrollY / range)) : 0})`;
    topButton.hidden = window.scrollY < 700;
    pending = false;
  };
  const schedule = () => {
    if (!pending) { pending = true; requestAnimationFrame(update); }
  };
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule);
  document.addEventListener('toggle', schedule, true);
  update();
  if (!reduced.matches && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          entry.target.classList.add('motion-visible');
          observer.unobserve(entry.target);
        }
      }
    }, { threshold: 0.04 });
    document.querySelectorAll('.hero__copy, .hero__visual, .dhero__copy, .prereq, .band, .dmod, .how__item, .after__item, .path-card, .landing-intro, .architecture').forEach((el, i) => {
      el.classList.add('motion-ready');
      el.style.setProperty('--reveal-delay', `${Math.min(i % 4 * 65, 195)}ms`);
      observer.observe(el);
    });
    document.addEventListener('focusin', event => {
      event.target.closest('.motion-ready')?.classList.add('motion-visible');
    });
    window.addEventListener('beforeprint', () => document.querySelectorAll('.motion-ready').forEach(el => el.classList.add('motion-visible')));
  }
  const visual = document.querySelector('.architecture');
  if (visual && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    visual.addEventListener('pointermove', event => {
      if (reduced.matches) return;
      const box = visual.getBoundingClientRect();
      visual.style.setProperty('--tilt-x', `${(event.clientY - box.top - box.height / 2) / -65}deg`);
      visual.style.setProperty('--tilt-y', `${(event.clientX - box.left - box.width / 2) / 65}deg`);
    });
    visual.addEventListener('pointerleave', () => {
      visual.style.setProperty('--tilt-x', '0deg');
      visual.style.setProperty('--tilt-y', '0deg');
    });
  }
})();
