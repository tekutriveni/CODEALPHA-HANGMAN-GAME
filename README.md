# 🎮 Hangman Game — Advanced Web Edition

> **CodeAlpha Python Programming Internship **

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0+-black?style=flat-square&logo=flask)
![HTML5](https://img.shields.io/badge/HTML5-CSS3-orange?style=flat-square&logo=html5)
![Status](https://img.shields.io/badge/Status-Complete-green?style=flat-square)

---

## 📌 About

A fully-featured **Hangman web game** built with **Python (Flask)** backend and a modern **HTML/CSS/JavaScript** frontend. The game logic runs entirely in Python — Flask handles all word selection, guess validation, hint generation, and session management via REST API endpoints.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎯 **3 Difficulty Levels** | Easy (8 lives), Medium (6 lives), Hard (4 lives + 30s timer) |
| 📂 **4 Word Categories** | Technology, Animals, Nature, Science |
| 🔀 **No Repeat Questions** | Tracks played words per category — all 20 words play before any repeats |
| 🏆 **Ranking System** | Bronze 🥉 → Silver 🥈 → Gold 🥇 → Diamond 💎 → Elite 👑 |
| 💾 **Persistent Score** | Player name + scores saved via localStorage — survive browser close & PC restart |
| 💡 **Hint System** | Reveal a hidden letter (costs 1 life) |
| ⏱️ **Countdown Timer** | Hard mode — 30 second countdown with visual bar |
| 🎨 **Animated Gallows** | SVG draws stroke-by-stroke on each wrong guess |
| 🃏 **Flip Card Letters** | Letters reveal with 3D flip animation |
| 🎉 **Confetti + Sounds** | Win celebration with confetti burst and Web Audio API sounds |
| 📊 **Live Stats** | Wins, Losses, Streak, Best Streak, Win % — all tracked |

---

## 🗂️ Project Structure

```
CodeAlpha_HangmanGame/
├── app.py                  ← Python Flask backend (main game logic)
├── requirements.txt        ← Python dependencies
├── README.md               ← This file
└── templates/
    └── index.html          ← Frontend UI (HTML + CSS + JS)
```

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/[YourUsername]/CodeAlpha_HangmanGame.git
cd CodeAlpha_HangmanGame
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
python app.py
```

> Browser opens automatically at **http://localhost:5000** 🎉

---

## 🔌 API Endpoints

The Python backend exposes these REST endpoints:

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serve the game UI |
| `POST` | `/api/new_game` | Start a new game round |
| `POST` | `/api/guess` | Submit a letter guess |
| `POST` | `/api/hint` | Request a hint (costs 1 life) |
| `POST` | `/api/timeout` | Handle Hard mode timer expiry |

---

## 🏆 Ranking System

| Rank | Icon | Wins Required |
|---|---|---|
| Bronze | 🥉 | 0 wins |
| Silver | 🥈 | 5 wins |
| Gold | 🥇 | 10 wins |
| Diamond | 💎 | 20 wins |
| Elite | 👑 | 35 wins |

---

## 🧠 Python Concepts Used

- `Flask` — web framework, routing, REST API
- `session` — server-side game state management
- `random` — word selection, hint generation
- `json` / `jsonify` — API request & response handling
- Functions, dictionaries, lists, sets
- OOP-style modular code structure

---

## 📸 Screenshots

> Game running at `http://localhost:5000`

- Name entry screen with score persistence
- Dark theme game board with animated SVG gallows
- Flip-card letter reveal with sound effects
- Rank-up toast notification with confetti

---

## 👤 Author

**[Teku Triveni]**
CodeAlpha Python Programming Internship
🔗 [www.linkedin.com/in/teku-triveni-08a623350]

---

## 🏢 Internship

This project was built as the **CodeAlpha Python Programming Internship**.

- 🌐 Website: [www.codealpha.tech](https://www.codealpha.tech)
- 📧 Email: services@codealpha.tech

---

*Made with ❤️ and Python 🐍*
