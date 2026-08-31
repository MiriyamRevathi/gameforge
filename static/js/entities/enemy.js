/**
 * GameForge Client JS Enemy Entity.
 * Implements 5 Enemy Types (Basic, Fast, Heavy, Ranged, Boss) and AI patrol/chase behaviors.
 */
class EnemyJS {
  constructor(config = {}) {
    this.id = config.id || `enemy-${Math.random().toString(36).substr(2, 9)}`;
    this.name = config.name || 'Goblin Scout';
    this.type = config.type || 'Basic'; // Basic, Fast, Heavy, Ranged, Boss
    this.x = config.x || 300;
    this.y = config.y || 300;
    this.vx = config.vx || 60;
    this.vy = config.vy || 0;
    this.width = config.width || 32;
    this.height = config.height || 32;

    this.health = config.health || 50;
    this.maxHealth = config.maxHealth || 50;
    this.damage = config.damage || 10;
    this.speed = config.speed || 80;

    this.isGrounded = false;
    this.facingRight = true;
    this.patrolLeft = config.patrolLeft || this.x - 100;
    this.patrolRight = config.patrolRight || this.x + 100;
    this.aiState = 'Patrol'; // Idle, Patrol, Chase, Attack, Hurt, Dead

    // Color by Type
    const colors = {
      Basic: '#ef4444',
      Fast: '#ec4899',
      Heavy: '#8b5cf6',
      Ranged: '#f59e0b',
      Boss: '#dc2626',
    };
    this.color = colors[this.type] || '#ef4444';
  }

  update(dt, playerPos) {
    if (this.health <= 0) {
      this.aiState = 'Dead';
      return;
    }

    if (playerPos) {
      const dist = Math.hypot(playerPos.x - this.x, playerPos.y - this.y);
      if (dist < 180) {
        this.aiState = 'Chase';
        const dir = playerPos.x > this.x ? 1 : -1;
        this.vx = dir * this.speed;
        this.facingRight = dir > 0;
        return;
      }
    }

    // Default Patrol
    this.aiState = 'Patrol';
    this.x += this.vx * dt;
    if (this.x > this.patrolRight) {
      this.x = this.patrolRight;
      this.vx = -Math.abs(this.speed);
      this.facingRight = false;
    } else if (this.x < this.patrolLeft) {
      this.x = this.patrolLeft;
      this.vx = Math.abs(this.speed);
      this.facingRight = true;
    }
  }

  takeDamage(amount) {
    this.health = Math.max(0, this.health - amount);
    if (this.health <= 0) {
      this.aiState = 'Dead';
      return true;
    }
    this.aiState = 'Hurt';
    return false;
  }
}

window.EnemyJS = EnemyJS;
