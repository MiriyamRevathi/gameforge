/**
 * GameForge Universal Modal Controller.
 * Handles opening/closing dialog overlays, backdrop clicks, and keyboard ESC key dismiss.
 */
class ModalManager {
  static open(modalId) {
    const modal = document.getElementById(modalId);
    if (!modal) return;
    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  static close(modalId) {
    const modal = document.getElementById(modalId);
    if (!modal) return;
    modal.classList.remove('active');
    document.body.style.overflow = '';
  }

  static initListeners() {
    // Backdrop click close
    document.querySelectorAll('.modal-overlay').forEach((overlay) => {
      overlay.addEventListener('click', (e) => {
        if (e.target === overlay) {
          overlay.classList.remove('active');
          document.body.style.overflow = '';
        }
      });
    });

    // Close buttons inside modals
    document.querySelectorAll('.modal-close-btn, [data-modal-close]').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        const modal = btn.closest('.modal-overlay');
        if (modal) {
          modal.classList.remove('active');
          document.body.style.overflow = '';
        }
      });
    });

    // ESC Key dismiss
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        document.querySelectorAll('.modal-overlay.active').forEach((modal) => {
          modal.classList.remove('active');
        });
        document.body.style.overflow = '';
      }
    });
  }
}

window.ModalManager = ModalManager;
document.addEventListener('DOMContentLoaded', () => ModalManager.initListeners());
