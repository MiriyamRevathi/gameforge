/**
 * GameForge Client-side GameLoop Manager.
 * Handles requestAnimationFrame, delta time calculations, and target FPS throttling.
 */
class GameLoop {
  constructor(updateCallback, renderCallback, targetFPS = 60) {
    this.updateCallback = updateCallback;
    this.renderCallback = renderCallback;
    this.targetFPS = targetFPS;
    this.frameInterval = 1000 / targetFPS;

    this.isRunning = false;
    this.isPaused = false;
    this.lastTime = 0;
    this.accumulatedTime = 0;
    this.fps = 0;
    this.frameCount = 0;
    this.fpsTimer = 0;
    this.animationFrameId = null;

    this.loop = this.loop.bind(this);
  }

  start() {
    if (this.isRunning) return;
    this.isRunning = true;
    this.isPaused = false;
    this.lastTime = performance.now();
    this.animationFrameId = requestAnimationFrame(this.loop);
  }

  stop() {
    this.isRunning = false;
    if (this.animationFrameId) {
      cancelAnimationFrame(this.animationFrameId);
      this.animationFrameId = null;
    }
  }

  pause() {
    this.isPaused = true;
  }

  resume() {
    if (this.isPaused) {
      this.isPaused = false;
      this.lastTime = performance.now();
    }
  }

  loop(currentTime) {
    if (!this.isRunning) return;

    const delta = currentTime - this.lastTime;
    this.lastTime = currentTime;
    this.accumulatedTime += delta;

    // Calculate FPS
    this.frameCount++;
    this.fpsTimer += delta;
    if (this.fpsTimer >= 1000) {
      this.fps = this.frameCount;
      this.frameCount = 0;
      this.fpsTimer -= 1000;
    }

    // Step physics & update
    if (!this.isPaused) {
      const clampedDelta = Math.min(delta / 1000, 0.05); // cap delta time to 50ms
      if (this.updateCallback) {
        this.updateCallback(clampedDelta);
      }
    }

    // Render frame
    if (this.renderCallback) {
      this.renderCallback();
    }

    this.animationFrameId = requestAnimationFrame(this.loop);
  }
}

window.GameLoop = GameLoop;
