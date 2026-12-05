const button = document.getElementById('fullscreen-toggle');
const links = [...document.querySelectorAll('.page-links a')];
const slides = [...document.querySelectorAll('.page')];
function updateFullscreen() {
  const active = Boolean(document.fullscreenElement);
  button.setAttribute('aria-pressed', String(active));
  button.setAttribute('aria-label', active ? '退出全螢幕' : '全螢幕');
  button.title = active ? '退出全螢幕' : '全螢幕';
  button.querySelector('.control-label').textContent = active ? '退出' : '全螢幕';
}
button.addEventListener('click', async () => {
  try {
    if (document.fullscreenElement) await document.exitFullscreen();
    else await document.documentElement.requestFullscreen();
  } catch (error) {
    button.title = '此瀏覽器無法進入全螢幕';
  }
});
document.addEventListener('fullscreenchange', updateFullscreen);
function updateCurrent() {
  const target = window.innerHeight * .38;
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

