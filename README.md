# 🏃 2D Runner Game

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2EA44F?style=for-the-badge&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-SoA%20Data--Oriented-6F42C1?style=for-the-badge)

A 2D endless runner game built with **Python** and **Pygame**, using a data-oriented (**Structure of Arrays**) architecture.
Originally inspired by a YouTube tutorial, heavily refactored and extended with custom movement mechanics, frame-independent physics, dynamic/double jumping, and an expanded scoring system.

---

## 📖 Overview

This project builds upon the foundations of a classic 2D Pygame runner and re-engineers it with a focus on clean game-loop architecture and smooth, consistent gameplay. Instead of relying on frame-bound movement and OOP sprite classes, the game uses **delta-time (`dt`) physics**, a strict **`Process Input -> Update -> Render`** loop, and parallel data arrays (C/C++ SoA style) to manage all entities efficiently.

## ✨ Key Features

- **Frame-Independent Physics (Delta Time):** Movement, gravity, sprite animations, and timers scale with `dt`, ensuring consistent gameplay speed regardless of frame rate.
- **Dynamic Jump & Double Jump:** Hold the jump key for a higher, floatier jump or tap briefly for a low hop, with an additional mid-air double jump.
- **Free Horizontal Movement & Screen Wrap:** Move freely left and right across the screen—crossing the right edge wraps the player back to the left side and awards a **+20 point bonus**.
- **Expanded Scoring & Survival Tracking:** Earn points both for clearing enemies (`+1`) and wrapping around the screen (`+20`), alongside real-time survival duration displayed on the Game Over screen.
- **Data-Oriented Design (SoA):** Entities (positions, hitboxes, speeds, animations, states) are stored in parallel arrays rather than OOP classes, paired with safe reverse-iteration removal.
- **Portable Asset Loading:** Uses Python's `pathlib` to resolve all graphics, fonts, and audio relative to the script directory, preventing path errors across different environments.

## 🎮 Controls

| Action | Input |
| :--- | :--- |
| **Start / Restart Game** | Any Key or Mouse Click |
| **Move Left / Right** | `Left Arrow` / `Right Arrow` |
| **Jump / Dynamic Jump (Hold)** | `Space` or `Up Arrow` |
| **Double Jump** | `Space` or `Up Arrow` *(mid-air)* |
| **Quit Game** | `Esc` |

---

## 📸 Preview

<img width="800" height="400" alt="gif_preview" src="https://github.com/user-attachments/assets/54b2d628-1b9d-4b5c-8e2b-540a3a60be16" />

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Game Library:** Pygame (`pygame`)
- **Standard Libraries:** `pathlib`, `random`, `sys`
- **Architecture:** Structured Game Loop (`Input -> Update -> Render`) & Data-Oriented SoA

---

## 📂 Project Structure

```text
├── audio/
│   ├── music.wav             # Background soundtrack
│   ├── jump.mp3              # Jump sound effect
│   └── death_sound.mp3       # Game over sound effect
├── font/
│   └── Pixeltype.ttf         # Retro pixel font
├── graphics/
│   ├── Fly/                  # Flying enemy animation frames
│   ├── Player/               # Player sprites (walk, stand, jump, dead, icon)
│   ├── Snail/                # Ground enemy animation frames
│   ├── Text/                 # Menu UI graphics
│   ├── sky.png               # Background sky layer
│   └── ground.png            # Foreground ground layer
├── init_vars_lib.py          # Pygame initialization, asset loading & game state variables
├── main.py                   # Core game loop (Input, Update, Render)
└── README.md                 # Project documentation
```

---

## 🚀 Getting Started (Run Locally)

To run this game locally on your machine:

1. Clone the repository:
   ```bash
   git clone https://github.com/frijos11/2D-Runner-Game.git
   ```
2. Navigate to the project directory:
   ```bash
   cd 2D-Runner-Game
   ```
3. Install Pygame:
   ```bash
   pip install pygame
   ```
4. Run the game:
   ```bash
   python main.py
   ```

---

## 📌 Planned Improvements

- [ ] **Better Enemy Spawn Logic:** Replace the fixed event timer with a `dt`-based spawner featuring progressive difficulty and fair enemy spacing.

## 🙌 Credits

- **Original Tutorial:** Inspired by [The Ultimate Introduction to Pygame](https://www.youtube.com/watch?v=AY9MnQ4x3zk) by **Clear Code**.
- **Assets:** Base sprites, audio, and pixel font are sourced from the tutorial's asset pack.
