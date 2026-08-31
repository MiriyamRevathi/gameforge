/**
 * GameForge Developer Debug Overlay UI.
 * Handles live FPS updates, entity inspector toggles, and event log auto-scrolling.
 */
class DevToolsOverlay {
  static init() {
    console.log('GameForge Developer Debug Overlay initialized.');
  }

  static toggleHitboxes(engine) {
    if (engine && engine.renderer) {
      engine.renderer.debugDraw = !engine.renderer.debugDraw;
      if (window.ToastManager) {
        ToastManager.info(`Debug Hitboxes: ${engine.renderer.debugDraw ? 'ON' : 'OFF'}`, 'Dev Tools');
      }
    }
  }
}

window.DevToolsOverlay = DevToolsOverlay;
document.addEventListener('DOMContentLoaded', () => DevToolsOverlay.init());
