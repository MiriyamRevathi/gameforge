/**
 * GameForge Client Particle System.
 * Renders explosion bursts, blood splatters, trail effects, and sparks on Canvas.
 */
class ParticleJS {
  constructor(x, y, vx, vy, color, size, lifetime) {
    this.x = x;
    this.y = y;
    this.vx = vx;
    this.vy = vy;
    this.color = color;
    this.size = size;
    this.lifetime = lifetime;
    this.maxLifetime = lifetime;
    this.alpha = 1.0;
  }

  update(dt) {
    this.lifetime -= dt;
    if (this.lifetime <= 0) return false;

    this.x += this.vx * dt;
    this.y += this.vy * dt;
    this.alpha = Math.max(0, this.lifetime / this.maxLifetime);
    return true;
  }

  render(ctx, cameraOffset) {
    ctx.save();
    ctx.globalAlpha = this.alpha;
    ctx.fillStyle = this.color;
    ctx.beginPath();
    ctx.arc(this.x - cameraOffset.x, this.y - cameraOffset.y, this.size, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }
}

class ParticleSystemJS {
  constructor() {
    this.particles = [];
  }

  spawnExplosion(x, y, color = '#ef4444', count = 20) {
    for (let i = 0; i < count; i++) {
      const angle = Math.random() * Math.PI * 2;
      const speed = 40 + Math.random() * 180;
      const vx = Math.cos(angle) * speed;
      const vy = Math.sin(angle) * speed;
      const size = 2 + Math.random() * 4;
      const life = 0.2 + Math.random() * 0.5;
      this.particles.push(new ParticleJS(x, y, vx, vy, color, size, life));
    }
  }

  update(dt) {
    this.particles = this.particles.filter((p) => p.update(dt));
  }

  render(ctx, cameraOffset) {
    this.particles.forEach((p) => p.render(ctx, cameraOffset));
  }

  clear() {
    this.particles = [];
  }
}

window.ParticleSystemJS = ParticleSystemJS;
