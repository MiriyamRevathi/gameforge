/**
 * GameForge Input Manager.
 * Listens for keyboard keys and mouse clicks, mapping them to game controls.
 */
class InputManager {
  constructor() {
    this.keys = {};
    this.keyJustPressed = {};
    this.mouse = { x: 0, y: 0, isDown: false, click: false };

    this.onKeyDown = this.onKeyDown.bind(this);
    this.onKeyUp = this.onKeyUp.bind(this);
    this.onMouseMove = this.onMouseMove.bind(this);
    this.onMouseDown = this.onMouseDown.bind(this);
    this.onMouseUp = this.onMouseUp.bind(this);

    this.attach();
  }

  attach() {
    window.addEventListener('keydown', this.onKeyDown);
    window.addEventListener('keyup', this.onKeyUp);
    window.addEventListener('mousemove', this.onMouseMove);
    window.addEventListener('mousedown', this.onMouseDown);
    window.addEventListener('mouseup', this.onMouseUp);
  }

  detach() {
    window.removeEventListener('keydown', this.onKeyDown);
    window.removeEventListener('keyup', this.onKeyUp);
    window.removeEventListener('mousemove', this.onMouseMove);
    window.removeEventListener('mousedown', this.onMouseDown);
    window.removeEventListener('mouseup', this.onMouseUp);
  }

  onKeyDown(e) {
    if (!this.keys[e.code]) {
      this.keyJustPressed[e.code] = true;
    }
    this.keys[e.code] = true;
  }

  onKeyUp(e) {
    this.keys[e.code] = false;
    this.keyJustPressed[e.code] = false;
  }

  onMouseMove(e) {
    this.mouse.x = e.clientX;
    this.mouse.y = e.clientY;
  }

  onMouseDown(e) {
    this.mouse.isDown = true;
    this.mouse.click = true;
  }

  onMouseUp(e) {
    this.mouse.isDown = false;
  }

  isKeyDown(code) {
    return !!this.keys[code];
  }

  isKeyJustPressed(code) {
    const val = !!this.keyJustPressed[code];
    this.keyJustPressed[code] = false;
    return val;
  }

  // Key Mappings
  isLeft() {
    return this.isKeyDown('KeyA') || this.isKeyDown('ArrowLeft');
  }

  isRight() {
    return this.isKeyDown('KeyD') || this.isKeyDown('ArrowRight');
  }

  isJump() {
    return this.isKeyJustPressed('Space') || this.isKeyJustPressed('KeyW') || this.isKeyJustPressed('ArrowUp');
  }

  isAttack() {
    return this.isKeyJustPressed('KeyJ') || this.isKeyJustPressed('KeyF') || this.mouse.click;
  }

  isDash() {
    return this.isKeyDown('ShiftLeft') || this.isKeyDown('ShiftRight');
  }

  resetFrameInputs() {
    this.keyJustPressed = {};
    this.mouse.click = false;
  }
}

window.InputManager = InputManager;
