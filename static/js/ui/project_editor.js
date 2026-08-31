/**
 * GameForge Project Editor Form Validation JS.
 */
class ProjectEditorUI {
  static init() {
    const form = document.querySelector('form[action*="/update"]');
    if (form) {
      form.addEventListener('submit', (e) => {
        const nameInput = form.querySelector('input[name="name"]');
        if (nameInput && !nameInput.value.trim()) {
          e.preventDefault();
          if (window.ToastManager) {
            ToastManager.error('Project name cannot be empty.', 'Validation Error');
          }
        }
      });
    }
  }
}

window.ProjectEditorUI = ProjectEditorUI;
document.addEventListener('DOMContentLoaded', () => ProjectEditorUI.init());
