/**
 * GameForge Client Projectile Entity.
 * Handles ranged attacks for players and ranged enemies.
 */
class ProjectileJS {
  constructor(x, y, vx, vy, damage = 15, isPlayerOwned = true, color = '#38bdf8') {
    this.x = x;
    this.y = y;
    this.vx = vx;
    this.vy = vy;
    this.damage = damage;
    this.isPlayerOwned = isPlayerOwned;
    this.color = color;
    this.radius = 4;
    this.lifetime = 2.0; // seconds
  }

  update(dt) {
    this.lifetime -= dt;
    if (this.lifetime <= 0) return false;

    this.x += this.vx * dt;
    this.y += this.vy * dt;
    return true;
  }

  render(ctx, cameraOffset) {
    ctx.save();
    ctx.fillStyle = this.color;
    ctx.beginPath();
    ctx.arc(this.x - cameraOffset.x, this.y - cameraOffset.y, this.radius, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }
}

window.ProjectileJS = ProjectileJS;
