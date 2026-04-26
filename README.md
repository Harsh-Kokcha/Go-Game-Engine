# Mini Go - AI Agent Assignment

A simplified variant of the board game Go, implemented in Python, where two AI agents compete on a 19×19 board. The project includes a full game engine, a pygame-based GUI, and two pluggable agent implementations — a Monte Carlo simulation agent and a random baseline agent.

---

## Project Overview

This assignment implements a **"Mini" Go** game with simplified rules to make it tractable for AI agents. The game engine enforces legal moves, tracks groups and liberties, and determines winners automatically. Two agents — `Agent1` (Monte Carlo) and `Agent2` (Random) — compete as BLACK and WHITE respectively.

---

## Project Structure

```
Assignment_1/
├── match.py          # Entry point — sets up and runs a match between agents
├── group1.py         # Agent1: Monte Carlo simulation agent (plays BLACK)
├── group2.py         # Agent2: Random baseline agent (plays WHITE)
├── requirements.txt  # Python dependencies
├── img/
│   └── Board.jpg     # Board image used in documentation
└── game/
    ├── go.py         # Full game backend: Board, Group, legal actions, game logic
    ├── ui.py         # Pygame GUI layer on top of the game backend
    ├── util.py       # PointDict utility for tracking stones and liberties
    └── images/       # Saved board screenshots from completed matches
```

---

## Game Rules

This simplified version of Go shares core concepts (stones, groups, liberties) with the original game, but with restricted legal actions and simplified winning conditions.

### Legal Actions (priority order)
1. **Winning move:** If any opponent group has exactly 1 liberty, the legal actions are those liberties — place there to capture immediately.
2. **Saving move:** If any of your own groups has exactly 1 liberty, the legal actions are those liberties — try to save them.
3. **Attacking move:** Otherwise, legal actions are all liberties of the opponent's groups.
4. **Suicidal moves are never legal.**

### Winning Conditions
- You **capture** any opponent group (reduce it to 0 liberties), **OR**
- The opponent has **no legal actions** available.

### Other Rules
- BLACK always moves first, with the first stone fixed at board center `(10, 10)`.
- Board size: 19×19 (indices 1–19).

---

## Agents

### Agent1 - Monte Carlo Simulation (`group1.py`)
Plays as **BLACK**. Uses a time-limited Monte Carlo rollout strategy:
- For each available legal action, simulates random playouts from that state.
- Tracks win rates per action over as many rollouts as possible within the time limit.
- Returns the action with the highest win rate.

| Parameter | Default | Description |
|---|---|---|
| `rollout_limit` | 1000 | Max rollouts per move |
| `time_limit` | 20.0s | Time budget per move |

### Agent2 - Random Baseline (`group2.py`)
Plays as **WHITE**. Selects a uniformly random legal action each turn. Serves as the baseline opponent.

---

## Game Engine (`game/go.py`)

The core backend manages all game state:

| Class / Function | Description |
|---|---|
| `Board` | Main game state — legal actions, groups, liberties, winner tracking |
| `Group` | Represents a connected group of same-colored stones and its liberties |
| `Board.put_stone()` | Places a stone and updates all game state (groups, liberties, winner) |
| `Board.get_legal_actions()` | Returns cached legal actions for the current player |
| `Board.generate_successor_state()` | Returns a deep copy of the board after an action — used for simulation |
| `Board.copy()` | Manual deep copy preserving all group reference relationships |
| `PointDict` | Efficient dict mapping `(color, point)` → list of groups |

---

## GUI (`game/ui.py`)

Built with **pygame** on an 820×820 pixel canvas:
- Draws stones (black/white circles) and legal action hints (blue dots) in real time.
- Supports human vs. agent play — click a blue dot to place your stone.
- Saves board screenshots to `game/images/` at match end.

---

## Getting Started

### 1. Create Environment

```bash
conda create -n ai_assign python=3.11
conda activate ai_assign
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run a Match

```bash
python match.py
```

By default, `Agent1` (Monte Carlo) plays BLACK and `Agent2` (Random) plays WHITE, with the GUI enabled and board images saved to `game/images/`.

---

## Customising a Match

Edit `match.py` to swap agents or disable the GUI:

```python
# Agent vs Agent (no GUI, faster)
match = Match(agent_black=Agent1('black'), agent_white=Agent2('white'), gui=False)

# Human vs Agent (GUI required)
match = Match(agent_black=None, agent_white=Agent2('white'))
```

---

## Dependencies

```
pygame
numpy
```

---

## 📄 License

Developed for BITS Pilani's Artificial Intelligence course (Assignment 1). For academic use only.
