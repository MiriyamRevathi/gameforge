/**
 * GameForge 2D Canvas Lighting System.
 * Renders radial light sources, dark ambient lighting overlays, and glowing torch/magic effects.
 */
class CanvasLightingJS {
  constructor(width = 1024, height = 576) {
    this.width = width;
    this.height = height;
    this.ambientColor = 'rgba(10, 12, 16, 0.6)'; // dark ambient
    this.lightSources = [];
  }

  addLightSource(x, y, radius = 120, color = '#f59e0b', intensity = 0.8) {
    this.lightSources.push({ x, y, radius, color, intensity });
  }

  clearLights() {
    this.lightSources = [];
  }

  render(ctx, cameraOffset) {
    if (this.lightSources.length === 0) return;

    ctx.save();
    // Render dark ambient overlay
    ctx.fillStyle = this.ambientColor;
    ctx.fillRect(0, 0, this.width, this.height);

    // Blend radial lights using destination-out or lighter composition
    ctx.globalCompositeOperation = 'destination-out';

    this.lightSources.forEach((light) => {
      const screenX = light.x - cameraOffset.x;
      const screenY = light.y - cameraOffset.y;

      const grad = ctx.createRadialGradient(screenX, screenY, 0, screenX, screenY, light.radius);
      grad.addColorStop(0, `rgba(255, 255, 255, ${light.intensity})`);
      grad.addColorStop(1, 'rgba(255, 255, 255, 0)');

      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(screenX, screenY, light.radius, 0, Math.PI * 2);
      ctx.fill();
    });

    ctx.restore();
  }
}

window.CanvasLightingJS = CanvasLightingJS;
