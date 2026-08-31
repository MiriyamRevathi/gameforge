/**
 * GameForge LocalStorage & Server Sync Save Manager.
 */
class SaveManagerJS {
  static saveToLocalStorage(key, data) {
    try {
      localStorage.setItem(`gameforge_save_${key}`, JSON.stringify(data));
      if (window.ToastManager) {
        ToastManager.success('Game state saved locally.', 'Save Manager');
      }
    } catch (e) {
      console.error('Failed to save to localStorage:', e);
    }
  }

  static loadFromLocalStorage(key) {
    try {
      const data = localStorage.getItem(`gameforge_save_${key}`);
      return data ? JSON.parse(data) : null;
    } catch (e) {
      console.error('Failed to load from localStorage:', e);
      return null;
    }
  }
}

window.SaveManagerJS = SaveManagerJS;
