/**
 * GameForge In-Game HUD Quest Tracker Overlay.
 */
class QuestTrackerJS {
  static renderQuestHUD(ctx, activeQuests = []) {
    if (!activeQuests || activeQuests.length === 0) return;

    ctx.save();
    ctx.fillStyle = 'rgba(15, 23, 42, 0.85)';
    ctx.fillRect(10, 80, 220, 100);
    ctx.strokeStyle = '#263147';
    ctx.strokeRect(10, 80, 220, 100);

    ctx.font = 'bold 12px Segoe UI, sans-serif';
    ctx.fillStyle = '#6366f1';
    ctx.fillText('ACTIVE QUESTS', 20, 98);

    ctx.font = '11px Segoe UI, sans-serif';
    ctx.fillStyle = '#f1f5f9';
    activeQuests.forEach((q, idx) => {
      ctx.fillText(`• ${q.title || 'Genesis Trial'}`, 20, 118 + idx * 18);
    });
    ctx.restore();
  }
}

window.QuestTrackerJS = QuestTrackerJS;
