/**
 * GameForge HTML5 Canvas 2D Renderer.
 * Manages canvas context, tilemap drawing, sprite rendering, debug hitboxes, and particle FX.
 */
class CanvasRenderer {
  constructor(canvas) {
    this.canvas = canvas;
    this.ctx = canvas.getContext('2d');
    this.width = canvas.width;
    this.height = canvas.height;
    this.debugDraw = false;
  }

  resize(width, height) {
    this.width = width;
    this.height = height;
    this.canvas.width = width;
    this.canvas.height = height;
  }

  clear(color = '#0a0c10') {
    this.ctx.fillStyle = color;
    this.ctx.fillRect(0, 0, this.width, this.height);
  }

  drawGrid(tileSize = 32, cameraOffset = { x: 0, y: 0 }) {
    this.ctx.save();
    this.ctx.strokeStyle = '#1e293b';
    this.ctx.lineWidth = 1;

    const startX = -(cameraOffset.x % tileSize);
    const startY = -(cameraOffset.y % tileSize);

    for (let x = startX; x < this.width; x += tileSize) {
      this.ctx.beginPath();
      this.ctx.moveTo(x, 0);
      this.ctx.lineTo(x, this.height);
      this.ctx.stroke();
    }

    for (let y = startY; y < this.height; y += tileSize) {
      this.ctx.beginPath();
      this.ctx.moveTo(0, y);
      this.ctx.lineTo(this.width, y);
      this.ctx.stroke();
    }

    this.ctx.restore();
  }

  drawTileMap(tilemapData, tileSize = 32, cameraOffset = { x: 0, y: 0 }) {
    if (!tilemapData || !tilemapData.grid_data) return;

    this.ctx.save();
    const rows = tilemapData.grid_data.length;
    const cols = tilemapData.grid_data[0].length;

    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const tileType = tilemapData.grid_data[r][c];
        if (tileType === 0) continue; // Empty space

        const screenX = c * tileSize - cameraOffset.x;
        const screenY = r * tileSize - cameraOffset.y;

        // Skip offscreen tiles
        if (
          screenX + tileSize < 0 ||
          screenX > this.width ||
          screenY + tileSize < 0 ||
          screenY > this.height
        ) {
          continue;
        }

        switch (tileType) {
          case 1: // Solid ground
            this.ctx.fillStyle = '#334155';
            this.ctx.fillRect(screenX, screenY, tileSize, tileSize);
            this.ctx.strokeStyle = '#475569';
            this.ctx.strokeRect(screenX, screenY, tileSize, tileSize);
            break;

          case 2: // Platform
            this.ctx.fillStyle = '#0284c7';
            this.ctx.fillRect(screenX, screenY, tileSize, 8);
            break;

          case 3: // Hazard Spike
            this.ctx.fillStyle = '#ef4444';
            this.ctx.beginPath();
            this.ctx.moveTo(screenX, screenY + tileSize);
            this.ctx.lineTo(screenX + tileSize / 2, screenY);
            this.ctx.lineTo(screenX + tileSize, screenY + tileSize);
            this.ctx.closePath();
            this.ctx.fill();
            break;

          case 7: // Exit portal
            this.ctx.fillStyle = '#10b981';
            this.ctx.fillRect(screenX + 4, screenY + 4, tileSize - 8, tileSize - 8);
            break;
        }
      }
    }
    this.ctx.restore();
  }

  drawRect(x, y, w, h, color, fill = true) {
    this.ctx.save();
    if (fill) {
      this.ctx.fillStyle = color;
      this.ctx.fillRect(x, y, w, h);
    } else {
      this.ctx.strokeStyle = color;
      this.ctx.lineWidth = 2;
      this.ctx.strokeRect(x, y, w, h);
    }
    this.ctx.restore();
  }

  drawCircle(x, y, radius, color, fill = true) {
    this.ctx.save();
    this.ctx.beginPath();
    this.ctx.arc(x, y, radius, 0, Math.PI * 2);
    if (fill) {
      this.ctx.fillStyle = color;
      this.ctx.fill();
    } else {
      this.ctx.strokeStyle = color;
      this.ctx.stroke();
    }
    this.ctx.restore();
  }

  drawText(text, x, y, options = {}) {
    this.ctx.save();
    this.ctx.font = options.font || '14px Segoe UI, sans-serif';
    this.ctx.fillStyle = options.color || '#f1f5f9';
    this.ctx.textAlign = options.align || 'left';
    this.ctx.fillText(text, x, y);
    this.ctx.restore();
  }
}

window.CanvasRenderer = CanvasRenderer;
