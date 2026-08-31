# GameForge — Full-Stack Browser Game Development & Engine Platform

GameForge is a complete, fully functional, browser-based 2D Game Development & Engine Platform. Built with Python 3.10+ (Flask, Jinja2) on the backend and modular Vanilla JavaScript with HTML5 Canvas on the frontend, GameForge enables creators to design, edit, test, debug, analyze, and play 2D games directly in their browser.

---

## 🌟 Features

- **HTML5 Canvas 2D Game Engine**: Real-time requestAnimationFrame game loop with target 60 FPS throttling, AABB physics, spatial hashing broad-phase collision detection, Web Audio API retro sound synthesizer, and particle FX emitters.
- **Player Progression System**: Leveling curves, stamina regeneration, experience payouts, health management, respawns, and checkpoint saving.
- **Enemy AI System**: 5 distinct enemy types (Basic, Fast, Heavy, Ranged, Boss) with Finite State Machines (Idle, Patrol, Chase, Attack, Hurt, Retreat, Dead), line-of-sight detection, and multi-phase boss mechanics.
- **Combat System**: Server-side damage formulas, critical hit calculations, physical/magical/true damage mitigation, attack cooldowns, hitboxes, and combat telemetry.
- **Inventory & Loot System**: 30-slot grid inventory, item stacking, equipment loadouts (Weapons, Armor, Consumables, Collectibles), and drag-and-drop / click-to-equip mechanics.
- **Level & Map Editor**: Visual 2D grid matrix tilemap painter, spawn point configuration, objective triggers, and level selection.
- **Quest & Achievement Engine**: Main and side quest tracking, objective counters, unlock triggers, speed runner badges, and high score trophies.
- **Local Save/Load System**: Atomic JSON file persistence, slot management, auto-backups, and progress restoration.
- **Analytics Dashboard**: Real-time play session telemetry, completion rates, death count heatmaps, and level clear rate breakdowns.
- **Global Leaderboard**: Local high score ranking table with sorting and score submissions.
- **Developer Debug Dashboard**: Real-time FPS counter, entity inspection, debug hitbox overlays, and live event log stream.
- **Admin Portal**: System health monitoring (CPU, memory, disk allocation), diagnostic report triggers, audit logs, and global settings toggles.

---

## 🏗️ Architecture & Technology Stack

- **Backend**: Python 3.10+, Flask, Jinja2
- **Frontend**: HTML5, CSS3, Vanilla JavaScript (ES6+), HTML5 Canvas 2D
- **Persistence**: Local Atomic JSON File-based storage (Zero SQL or external databases)
- **Testing**: pytest

---

## 📦 Dependency Manifests & Lockfiles

GameForge includes complete dependency manifests and locked lockfiles for Python and Node.js environments:

- **Manifest Files**: `requirements.txt`, `pyproject.toml`, `package.json`, `Pipfile`
- **Lockfile Files**: `poetry.lock`, `package-lock.json`, `Pipfile.lock`, `requirements.lock`

---

## 🚀 Installation & Setup Instructions

### Option 1: Standard Pip (from requirements.txt)
```bash
pip install -r requirements.txt
```

### Option 2: Locked Pip Installation (from requirements.lock)
```bash
pip install -r requirements.lock
```

### Option 3: Poetry Locked Installation (using poetry.lock & pyproject.toml)
```bash
poetry install
```

### Option 4: Pipenv Locked Installation (using Pipfile & Pipfile.lock)
```bash
pipenv install
```

### Option 5: npm Static Asset Setup (using package.json & package-lock.json)
```bash
npm install
```

---

## 🏃 Running Instructions

Start the GameForge application locally:
```bash
python app.py
```

Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 🧪 Testing Instructions

Run the pytest test suite:
```bash
pytest -v
```

To run with coverage:
```bash
pytest --cov=. -v
```

---

## 🐳 Docker Instructions

Build the Docker container image:
```bash
docker build -t gameforge:latest .
```

Run the container:
```bash
docker run -d -p 5000:5000 --name gameforge_app gameforge:latest
```

Access the app at `http://127.0.0.1:5000`.

---

## 🎮 Game Controls

| Action | Keyboard / Mouse Control |
| :--- | :--- |
| **Move Left / Right** | `A` / `D` or `Left Arrow` / `Right Arrow` |
| **Jump** | `Space` or `W` or `Up Arrow` |
| **Attack** | `J` or `F` or `Left Mouse Click` |
| **Pause / Resume** | `P` or Pause Button |

---

## 📁 Project Structure

```
gameforge/
├── app.py
├── config.py
├── requirements.txt
├── requirements.lock
├── pyproject.toml
├── Dockerfile
├── README.md
│
├── engine/                 # Physics 2D, Collisions, Spatial Hash, Camera, Particles
├── game/                   # Player, Enemy AI, Combat, Levels, Quests, Inventory, World
├── models/                 # Domain Dataclasses with strict __init__ constructors
├── repositories/           # Atomic JSON file persistence storage
├── services/               # Service business logic layer
├── routes/                 # Flask Blueprints for Dashboard, Projects, Engine, Admin, API
├── utils/                  # Vector2D, Math, Validation, JSON, Security, Logging
├── diagnostics/            # Health Checker & Error Logger
├── analytics/              # Telemetry Processor & Report Generator
├── storage/                # Persistent JSON storage files
├── static/                 # CSS Architecture & Vanilla JS Canvas Engine Modules
├── templates/              # Jinja2 HTML5 Templates
└── tests/                  # Pytest test suite
```

---

## 🔄 Development & Git PR Workflow

The repository maintains a clean Git history developed through feature branches merged via Pull Requests:
1. `feature/project-foundation` — Initial Flask architecture & dark UI templates
2. `feature/models-repositories` — Domain models & atomic JSON persistence
3. `feature/game-engine-core` — HTML5 Canvas engine & Python simulation
4. `feature/player-combat-system` — Player progression & Combat calculations
5. `feature/enemy-ai-system` — Enemy AI behaviors & Boss mechanics
6. `feature/level-inventory-system` — Level matrix painter & Inventory management
7. `feature/quests-achievements` — Quest engine & Achievement triggers
8. `feature/save-analytics-system` — Save/load manager & Telemetry processor
9. `feature/dev-admin-tools` — Developer debug dashboard & Admin portal
10. `feature/ui-ux-refinement` — Procedural level generator & UI modules
11. `feature/testing-documentation` — Pytest test suite & Documentation
