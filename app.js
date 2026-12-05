const button = document.getElementById('fullscreen-toggle');
const links = [...document.querySelectorAll('.page-links a')];
const slides = [...document.querySelectorAll('.page')];
const root = document.documentElement;
function updateFullscreen() {
  const native = Boolean(document.fullscreenElement);
  const reading = root.classList.contains('reading-mode');
  const active = native || reading;
  button.setAttribute('aria-pressed', String(active));
  button.setAttribute('aria-label', active ? (reading ? '退出滿版閱讀' : '退出全螢幕') : '全螢幕');
  button.title = active ? (reading ? '退出滿版閱讀' : '退出全螢幕') : '全螢幕';
  button.querySelector('.control-label').textContent = active ? '退出' : '全螢幕';
  button.querySelector('.fullscreen-icon').textContent = active ? '×' : '⛶';
}
button.addEventListener('click', async () => {
  if (root.classList.contains('reading-mode')) {
    root.classList.remove('reading-mode');
    updateFullscreen();
    return;
  }
  try {
    if (document.fullscreenElement) await document.exitFullscreen();
    else if (typeof root.requestFullscreen === 'function' && document.fullscreenEnabled !== false) {
      await root.requestFullscreen();
    } else {
      root.classList.add('reading-mode');
      updateFullscreen();
    }
  } catch (error) {
    root.classList.add('reading-mode');
    updateFullscreen();
  }
});
document.addEventListener('fullscreenchange', updateFullscreen);
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && root.classList.contains('reading-mode')) {
    root.classList.remove('reading-mode');
    updateFullscreen();
  }
});
function updateCurrent() {
  const target = (window.visualViewport?.height || window.innerHeight) * .38;
  let current = 0;
  for (let i = 0; i < slides.length; i++) {
    const rect = slides[i].getBoundingClientRect();
    if (rect.top <= target) current = i;
  }
  links.forEach((link, index) => {
    if (index === current) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  });
}
let scheduled = false;
window.addEventListener('scroll', () => {
  if (scheduled) return;
  scheduled = true;
  requestAnimationFrame(() => { updateCurrent(); scheduled = false; });
}, { passive: true });
window.addEventListener('resize', updateCurrent);
updateCurrent();

