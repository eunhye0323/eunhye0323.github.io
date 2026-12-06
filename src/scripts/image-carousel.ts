class ImageCarousel extends HTMLElement {
  connectedCallback() {
    if (this.hasAttribute('data-ready')) return;
    const slides = Array.from(this.querySelectorAll<HTMLElement>('.sstdv-slide'));
    const controls = this.querySelector<HTMLElement>('.sstdv-carousel-controls');
    const status = this.querySelector<HTMLElement>('[data-status]');
    if (!slides.length || !controls || !status) return;
    let current = 0;
    const show = (index: number) => {
      current = (index + slides.length) % slides.length;
      slides.forEach((slide, i) => { slide.hidden = i !== current; });
      status.textContent = `${current + 1} / ${slides.length}`;
    };
    this.querySelector('[data-prev]')?.addEventListener('click', () => show(current - 1));
    this.querySelector('[data-next]')?.addEventListener('click', () => show(current + 1));
    this.addEventListener('keydown', (event) => {
      const targets: Record<string, number> = {
        ArrowLeft: current - 1, ArrowRight: current + 1,
        Home: 0, End: slides.length - 1,
      };
      if (event.key in targets) {
        event.preventDefault();
        show(targets[event.key]);
      }
    });
    const fullscreen = this.querySelector<HTMLButtonElement>('[data-fullscreen]');
    if (fullscreen) {
      fullscreen.hidden = !document.fullscreenEnabled;
      fullscreen.addEventListener('click', async () => {
        try {
          if (document.fullscreenElement === this) await document.exitFullscreen();
          else await this.requestFullscreen();
        } catch {
          // Keep page navigation available when the browser denies fullscreen.
        }
      });
      this.addEventListener('fullscreenchange', () => {
        fullscreen.setAttribute('aria-pressed', String(document.fullscreenElement === this));
      });
    }
    show(0);
    this.setAttribute('data-ready', '');
    controls.hidden = false;
  }
}

if (!customElements.get('image-carousel')) {
  customElements.define('image-carousel', ImageCarousel);
}
