/**
 * GameForge Sprite Sheet & Animation Controller.
 * Slices 2D sprite sheets into frames for idle, run, jump, attack, and hurt animations.
 */
class SpriteAnimationJS {
  constructor(frameWidth = 32, frameHeight = 32, frameRate = 12) {
    this.frameWidth = frameWidth;
    this.frameHeight = frameHeight;
    this.frameRate = frameRate;
    this.frameTimer = 0;
    this.currentFrame = 0;
    this.animations = {};
    this.currentAnimation = 'idle';
  }

  addAnimation(name, frameIndices = [0]) {
    this.animations[name] = frameIndices;
  }

  play(name) {
    if (this.currentAnimation !== name && this.animations[name]) {
      this.currentAnimation = name;
      this.currentFrame = 0;
      this.frameTimer = 0;
    }
  }

  update(dt) {
    const frames = this.animations[this.currentAnimation];
    if (!frames || frames.length <= 1) return;

    this.frameTimer += dt;
    if (this.frameTimer >= 1.0 / this.frameRate) {
      this.frameTimer -= 1.0 / this.frameRate;
      this.currentFrame = (this.currentFrame + 1) % frames.length;
    }
  }

  getCurrentFrameIndex() {
    const frames = this.animations[this.currentAnimation];
    return frames ? frames[this.currentFrame] : 0;
  }
}

window.SpriteAnimationJS = SpriteAnimationJS;
