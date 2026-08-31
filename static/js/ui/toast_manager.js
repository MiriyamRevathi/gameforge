/**
 * GameForge Toast Notification Manager.
 * Renders floating alerts for success, error, warning, and info notifications.
 */
class ToastManager {
  static container = null;

  static init() {
    if (!ToastManager.container) {
      ToastManager.container = document.getElementById('toast-container');
    }
  }

  static show(message, title = 'Notification', type = 'info', duration = 4000) {
    ToastManager.init();
    if (!ToastManager.container) return;

    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;

    const icons = {
      success: '✅',
      error: '❌',
      warning: '⚠️',
      info: 'ℹ️',
    };

    toast.innerHTML = `
      <div class="toast-icon">${icons[type] || 'ℹ️'}</div>
      <div class="toast-content">
        <div class="toast-title">${ToastManager.escapeHtml(title)}</div>
        <div class="toast-message">${ToastManager.escapeHtml(message)}</div>
      </div>
      <div class="toast-close">&times;</div>
    `;

    toast.querySelector('.toast-close').addEventListener('click', () => {
      toast.remove();
    });

    ToastManager.container.appendChild(toast);

    if (duration > 0) {
      setTimeout(() => {
        if (toast.parentNode) {
          toast.remove();
        }
      }, duration);
    }
  }

  static success(message, title = 'Success') {
    ToastManager.show(message, title, 'success');
  }

  static error(message, title = 'Error') {
    ToastManager.show(message, title, 'error');
  }

  static warning(message, title = 'Warning') {
    ToastManager.show(message, title, 'warning');
  }

  static info(message, title = 'Info') {
    ToastManager.show(message, title, 'info');
  }

  static escapeHtml(str) {
    if (typeof str !== 'string') return '';
    return str.replace(/[&<>"']/g, (m) => {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#039;' }[m];
    });
  }
}

window.ToastManager = ToastManager;
document.addEventListener('DOMContentLoaded', () => ToastManager.init());
