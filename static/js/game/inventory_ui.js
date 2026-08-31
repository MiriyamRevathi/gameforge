/**
 * GameForge Client Inventory UI Controller.
 */
class InventoryUIJS {
  static init() {
    console.log('GameForge Inventory UI initialized.');
  }
}

window.InventoryUIJS = InventoryUIJS;
document.addEventListener('DOMContentLoaded', () => InventoryUIJS.init());
