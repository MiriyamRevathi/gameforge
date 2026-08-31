/**
 * GameForge Client Physics & AABB Tile Collision Resolver.
 */
class Physics2DJS {
  constructor(gravity = 980) {
    this.gravity = gravity;
  }

  updateBody(body, dt) {
    if (body.isKinematic || dt <= 0) return;

    // Apply Gravity
    if (!body.isGrounded) {
      body.vy += this.gravity * (body.gravityScale || 1.0) * dt;
    }

    // Apply Friction
    if (body.isGrounded) {
      body.vx *= body.friction || 0.85;
    }

    // Clamp speed
    const maxVx = body.maxSpeedX || 400;
    const maxVy = body.maxSpeedY || 800;
    body.vx = Math.max(-maxVx, Math.min(maxVx, body.vx));
    body.vy = Math.max(-maxVy, Math.min(maxVy, body.vy));

    // Update coordinates
    body.x += body.vx * dt;
    body.y += body.vy * dt;
  }

  resolveTileCollisions(body, tilemapData, tileSize = 32) {
    if (!tilemapData || !tilemapData.grid_data) return;

    const rows = tilemapData.grid_data.length;
    const cols = tilemapData.grid_data[0].length;
    body.isGrounded = false;

    // Horizontal Resolution
    let leftTile = Math.floor(body.x / tileSize);
    let rightTile = Math.floor((body.x + body.width) / tileSize);
    let topTile = Math.floor(body.y / tileSize);
    let bottomTile = Math.floor((body.y + body.height - 1) / tileSize);

    for (let r = Math.max(0, topTile); r <= Math.min(rows - 1, bottomTile); r++) {
      for (let c = Math.max(0, leftTile); c <= Math.min(cols - 1, rightTile); c++) {
        if (tilemapData.grid_data[r][c] === 1) { // Solid tile
          const tileX = c * tileSize;
          if (body.vx > 0) {
            body.x = tileX - body.width;
            body.vx = 0;
          } else if (body.vx < 0) {
            body.x = tileX + tileSize;
            body.vx = 0;
          }
        }
      }
    }

    // Vertical Resolution
    leftTile = Math.floor(body.x / tileSize);
    rightTile = Math.floor((body.x + body.width - 1) / tileSize);
    topTile = Math.floor(body.y / tileSize);
    bottomTile = Math.floor((body.y + body.height) / tileSize);

    for (let r = Math.max(0, topTile); r <= Math.min(rows - 1, bottomTile); r++) {
      for (let c = Math.max(0, leftTile); c <= Math.min(cols - 1, rightTile); c++) {
        const tile = tilemapData.grid_data[r][c];
        if (tile === 1 || tile === 2) { // Solid or Platform
          const tileY = r * tileSize;
          if (body.vy > 0 && (body.y + body.height) >= tileY && (body.y + body.height - body.vy * 0.1) <= tileY + 10) {
            body.y = tileY - body.height;
            body.vy = 0;
            body.isGrounded = true;
          } else if (body.vy < 0 && tile === 1) {
            body.y = tileY + tileSize;
            body.vy = 0;
          }
        }
      }
    }
  }
}

window.Physics2DJS = Physics2DJS;
