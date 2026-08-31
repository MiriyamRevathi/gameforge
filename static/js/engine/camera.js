/**
 * GameForge Client-side 2D Camera.
 * Follows player target smoothly with position clamping and screen shake.
 */
class Camera2DJS {
  constructor(viewportWidth = 1024, viewportHeight = 576) {
    this.viewportWidth = viewportWidth;
    this.viewportHeight = viewportHeight;
    this.x = 0;
    this.y = 0;
    this.lerpFactor = 0.1;
    this.worldWidth = 2048;
    this.worldHeight = 1152;

    this.shakeIntensity = 0;
    this.shakeDuration = 0;
    this.offsetX = 0;
    this.offsetY = 0;
  }

  follow(targetX, targetY, dt) {
    const desiredX = targetX - this.viewportWidth / 2;
    const desiredY = targetY - this.viewportHeight / 2;

    const maxX = Math.max(0, this.worldWidth - this.viewportWidth);
    const maxY = Math.max(0, this.worldHeight - this.viewportHeight);

    const clampedX = Math.max(0, Math.min(maxX, desiredX));
    const clampedY = Math.max(0, Math.min(maxY, desiredY));

    this.x += (clampedX - this.x) * this.lerpFactor;
    this.y += (clampedY - this.y) * this.lerpFactor;

    if (this.shakeDuration > 0) {
      this.shakeDuration -= dt;
      this.offsetX = (Math.random() - 0.5) * 2 * this.shakeIntensity;
      this.offsetY = (Math.random() - 0.5) * 2 * this.shakeIntensity;
    } else {
      this.offsetX = 0;
      this.offsetY = 0;
    }
  }

  shake(intensity = 8, duration = 0.25) {
    this.shakeIntensity = intensity;
    this.shakeDuration = duration;
  }

  getOffset() {
    return {
      x: this.x + this.offsetX,
      y: this.y + this.offsetY,
    };
  }
}

window.Camera2DJS = Camera2DJS;
