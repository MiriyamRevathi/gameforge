/**
 * GameForge Client Engine Core.
 * Orchestrates canvas loop, entity updates, player movement, combat physics, rendering, and HUD overlays.
 */
class EngineCore {
  constructor(canvasId, projectId) {
    this.canvas = document.getElementById(canvasId);
    if (!this.canvas) return;

    this.projectId = projectId;
    this.renderer = new CanvasRenderer(this.canvas);
    this.input = new InputManager();
    this.physics = new Physics2DJS();
    this.camera = new Camera2DJS(this.canvas.width, this.canvas.height);
    this.particles = new ParticleSystemJS();

    this.levelData = null;
    this.player = {
      x: 100,
      y: 300,
      vx: 0,
      vy: 0,
      width: 28,
      height: 44,
      speed: 220,
      jumpForce: 460,
      health: 100,
      maxHealth: 100,
      stamina: 100,
      maxStamina: 100,
      score: 0,
      lives: 3,
      isGrounded: false,
      facingRight: true,
      color: '#6366f1',
    };

    this.enemies = [];
    this.isPaused = false;
    this.isGameOver = false;
    this.isVictory = false;

    this.loop = new GameLoop(
      (dt) => this.update(dt),
      () => this.render(),
      60
    );
  }

  async loadLevel(levelId = 'lvl-genesis-1') {
    try {
      const data = await APIClient.get(`/api/v1/levels/${levelId}`);
      if (data && data.level) {
        this.levelData = data.level;
        if (this.levelData.player_spawn && this.levelData.player_spawn.position) {
          this.player.x = this.levelData.player_spawn.position.x;
          this.player.y = this.levelData.player_spawn.position.y;
        }

        // Setup Enemies
        this.enemies = (this.levelData.enemy_spawns || []).map((spawn, idx) => ({
          id: `enemy-${idx}`,
          name: spawn.entity_name,
          x: spawn.position.x,
          y: spawn.position.y,
          vx: 60,
          vy: 0,
          width: 32,
          height: 32,
          health: 50,
          maxHealth: 50,
          isGrounded: false,
          color: spawn.entity_name.includes('Fast') ? '#ec4899' : '#ef4444',
          patrolLeft: spawn.position.x - 100,
          patrolRight: spawn.position.x + 100,
        }));

        this.camera.worldWidth = (this.levelData.tilemap.cols || 32) * (this.levelData.tilemap.tile_size || 32);
        this.camera.worldHeight = (this.levelData.tilemap.rows || 18) * (this.levelData.tilemap.tile_size || 32);

        if (window.ToastManager) {
          ToastManager.success(`Loaded ${this.levelData.name}`, 'Game Engine Ready');
        }
      }
    } catch (err) {
      console.error('Failed to load level data:', err);
    }
  }

  start() {
    this.loop.start();
  }

  stop() {
    this.loop.stop();
  }

  pause() {
    this.isPaused = !this.isPaused;
    if (this.isPaused) this.loop.pause();
    else this.loop.resume();
  }

  update(dt) {
    if (this.isPaused || this.isGameOver || this.isVictory) return;

    // 1. Player Input & Movement
    if (this.input.isLeft()) {
      this.player.vx = -this.player.speed;
      this.player.facingRight = false;
    } else if (this.input.isRight()) {
      this.player.vx = this.player.speed;
      this.player.facingRight = true;
    } else {
      this.player.vx = 0;
    }

    if (this.input.isJump() && this.player.isGrounded) {
      this.player.vy = -this.player.jumpForce;
      this.player.isGrounded = false;
      if (window.SoundSynth) SoundSynth.playJump();
      this.particles.spawnExplosion(this.player.x + 14, this.player.y + 44, '#ffffff', 8);
    }

    if (this.input.isAttack()) {
      if (window.SoundSynth) SoundSynth.playAttack();
      this.performPlayerAttack();
    }

    // 2. Physics & Tilemap Collisions
    this.physics.updateBody(this.player, dt);
    if (this.levelData) {
      this.physics.resolveTileCollisions(this.player, this.levelData.tilemap);
    }

    // 3. Enemy AI Movement & Collisions
    this.enemies.forEach((enemy) => {
      if (enemy.health <= 0) return;

      // Simple patrol AI
      enemy.x += enemy.vx * dt;
      if (enemy.x > enemy.patrolRight) {
        enemy.x = enemy.patrolRight;
        enemy.vx = -Math.abs(enemy.vx);
      } else if (enemy.x < enemy.patrolLeft) {
        enemy.x = enemy.patrolLeft;
        enemy.vx = Math.abs(enemy.vx);
      }

      this.physics.updateBody(enemy, dt);
      if (this.levelData) {
        this.physics.resolveTileCollisions(enemy, this.levelData.tilemap);
      }

      // Check Player-Enemy Collision
      if (this.checkAABB(this.player, enemy)) {
        this.player.health = Math.max(0, this.player.health - 1);
        if (window.SoundSynth) SoundSynth.playHit();
        this.camera.shake(6, 0.15);
        if (this.player.health <= 0) {
          this.isGameOver = true;
          if (window.ToastManager) ToastManager.error('Game Over! Respawning...', 'Defeat');
        }
      }
    });

    // 4. Camera Follow
    this.camera.follow(this.player.x + this.player.width / 2, this.player.y + this.player.height / 2, dt);

    // 5. Particles Update
    this.particles.update(dt);
    this.input.resetFrameInputs();
  }

  performPlayerAttack() {
    const attackBox = {
      x: this.player.facingRight ? this.player.x + this.player.width : this.player.x - 40,
      y: this.player.y,
      width: 40,
      height: this.player.height,
    };

    this.enemies.forEach((enemy) => {
      if (enemy.health > 0 && this.checkAABB(attackBox, enemy)) {
        enemy.health -= 25;
        this.particles.spawnExplosion(enemy.x + 16, enemy.y + 16, '#ef4444', 15);
        if (enemy.health <= 0) {
          this.player.score += 100;
          if (window.SoundSynth) SoundSynth.playCoin();
          if (window.ToastManager) ToastManager.info(`Defeated ${enemy.name}! (+100 pts)`, 'Combat');
        }
      }
    });
  }

  checkAABB(rect1, rect2) {
    return (
      rect1.x < rect2.x + rect2.width &&
      rect1.x + rect1.width > rect2.x &&
      rect1.y < rect2.y + rect2.height &&
      rect1.y + rect1.height > rect2.y
    );
  }

  render() {
    const cameraOffset = this.camera.getOffset();
    this.renderer.clear('#0a0c10');

    // Draw Grid & TileMap
    this.renderer.drawGrid(32, cameraOffset);
    if (this.levelData) {
      this.renderer.drawTileMap(this.levelData.tilemap, 32, cameraOffset);
    }

    // Draw Particles
    this.particles.render(this.renderer.ctx, cameraOffset);

    // Draw Enemies
    this.enemies.forEach((enemy) => {
      if (enemy.health <= 0) return;
      const screenX = enemy.x - cameraOffset.x;
      const screenY = enemy.y - cameraOffset.y;
      this.renderer.drawRect(screenX, screenY, enemy.width, enemy.height, enemy.color);

      // Enemy Health bar
      this.renderer.drawRect(screenX, screenY - 8, enemy.width, 4, '#1e293b');
      this.renderer.drawRect(screenX, screenY - 8, (enemy.width * enemy.health) / enemy.maxHealth, 4, '#ef4444');
    });

    // Draw Player
    const playerScreenX = this.player.x - cameraOffset.x;
    const playerScreenY = this.player.y - cameraOffset.y;
    this.renderer.drawRect(playerScreenX, playerScreenY, this.player.width, this.player.height, this.player.color);

    // Draw Player Eye Direction Indicator
    const eyeX = this.player.facingRight ? playerScreenX + 18 : playerScreenX + 4;
    this.renderer.drawRect(eyeX, playerScreenY + 8, 6, 6, '#ffffff');

    // Render In-Game HUD Overlay
    this.renderHUD();
  }

  renderHUD() {
    // Health Bar
    this.renderer.drawRect(20, 20, 200, 16, 'rgba(15, 23, 42, 0.8)');
    this.renderer.drawRect(20, 20, (200 * this.player.health) / this.player.maxHealth, 16, '#10b981');
    this.renderer.drawText(`HP: ${this.player.health} / ${this.player.maxHealth}`, 25, 33, { font: '11px Segoe UI', color: '#ffffff' });

    // Stats
    this.renderer.drawText(`FPS: ${this.loop.fps}`, this.canvas.width - 80, 30, { color: '#06b6d4', font: '12px Segoe UI' });
    this.renderer.drawText(`Score: ${this.player.score}`, 20, 55, { color: '#f59e0b', font: 'bold 14px Segoe UI' });

    if (this.isPaused) {
      this.renderer.drawRect(0, 0, this.canvas.width, this.canvas.height, 'rgba(10, 12, 16, 0.7)');
      this.renderer.drawText('PAUSED', this.canvas.width / 2, this.canvas.height / 2, { align: 'center', font: 'bold 36px Segoe UI', color: '#ffffff' });
    }
  }
}

window.EngineCore = EngineCore;
