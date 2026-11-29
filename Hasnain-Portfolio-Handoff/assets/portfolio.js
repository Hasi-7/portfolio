document.documentElement.classList.add('js');
const printButton = document.querySelector('.print');
if (printButton) printButton.addEventListener('click', () => window.print());
for (const panel of document.querySelectorAll('details.aud')) {
  panel.addEventListener('toggle', () => {
    if (!panel.open) panel.querySelector('audio')?.pause();
  });
}
