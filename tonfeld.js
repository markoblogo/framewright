(() => {
  const panel = document.querySelector('.tf-demo');
  const steps = panel.querySelectorAll('[data-step]');
  const fix = panel.querySelector('.tf-fix');
  function show(frame, fixed) {
    panel.dataset.frame = frame;
    panel.classList.toggle('is-fixed', fixed);
    for (const step of steps) {
      step.setAttribute('aria-pressed', String(step.dataset.step === frame));
    }
    fix.setAttribute('aria-pressed', String(fixed));
    fix.textContent = fixed ? 'Undo fix' : 'Fix timing';
    const result = frame === '17' ? 'Before message' :
      frame === '18' && !fixed ? 'Message exposed' : 'Message covered';
    panel.querySelector('.tf-result').textContent = 'Frame ' + frame + ' · ' + result;
  }
  for (const step of steps) {
    step.addEventListener('click', () => show(step.dataset.step, panel.classList.contains('is-fixed')));
  }
  fix.addEventListener('click', () => show('18', !panel.classList.contains('is-fixed')));
})();
