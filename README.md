# ⚡ CYBER_HACK // CSP Network Infiltration System 

> An interactive, multi-level Cyberpunk node-hacking game and visualization tool built using Python, Streamlit, NetworkX, and Matplotlib.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🎮 Game Concept

In **CYBER_HACK**, you play as a Netrunner breaching corporate mainframe networks. Each security sector is represented as a network graph. To subvert a sector without triggering signal collisions or alarm protocols, you must assign frequency payloads (colors) to all system nodes.

Behind the cyberpunk theme, this system models a classic **Constraint Satisfaction Problem (CSP) / Graph Coloring Algorithm**.

---

## 🔬 How Constraints Work

1. **Unary Constraints (Node Domain):** Each node (e.g., *Router, Sentry, Vault*) only accepts specific frequency colors.
2. **Binary Constraints (Edge Collisions):** No two directly connected nodes can share the same frequency payload without causing a signal collision.
3. **Goal:** Fully assign valid payloads across the entire sector network graph while satisfying all constraints simultaneously.

---

## ✨ Features

- **Multi-Level Sector Progression:** Gradually increasing network complexity and topological depth across sectors.
- **Real-Time Graph Visualization:** Dynamic rendering powered by `NetworkX` and `Matplotlib` matching a dark terminal aesthetic.
- **AI Netrunner Auto-Solver:** Built-in recursive **Backtracking CSP Algorithm** that guarantees optimal grid solutions on demand.
- **Validation Engine:** Real-time feedback identifying rule violations, payload rejections, and signal collisions.
- **Interactive Level Completion:** Custom pop-up dialogs tracking sector clearance and replay options.

---

## 🚀 Quick Start

### 1. Prerequisites
Ensure you have Python 3.9 or higher installed on your machine.

### 2. Clone Repository
```bash
git clone [https://github.com/your-username/network_hack_game.git](https://github.com/your-username/network_hack_game.git)
cd network_hack_game
