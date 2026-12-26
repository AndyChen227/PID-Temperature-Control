<p align="right"><a href="README.zh.md"><img src="docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<div align="center">

# 🌡️ PID Temperature Control

**A small program that keeps a glass box at exactly 40 °C.**<br>
It heats when the box is too cold, cools when it is too warm, and learns how much is just enough.

![Python 3](https://img.shields.io/badge/Python-3-3776AB) ![Runs in simulation](https://img.shields.io/badge/runs%20in-simulation-5B6780) ![Finished](https://img.shields.io/badge/status-finished-27AE60)

<img src="docs/assets/chart-final.en.svg" alt="One real run: the temperature climbs from 20 to 40 degrees and stays within half a degree from second 25 on" width="92%">

[📘 Docs](docs/README.md) &nbsp;·&nbsp; [🧠 How it works](docs/how-it-works.md) &nbsp;·&nbsp; [🎛️ Choosing the numbers](docs/tuning.md) &nbsp;·&nbsp; [💻 Code](src/README.md)

</div>

## 👀 What it does

A houseplant needs 40 °C, but the room is only 20 °C, so its glass box loses heat all the time. Heating at full power would cook the plant. The program reads the thermometer once a second and decides how strongly to heat or cool.

<img src="docs/assets/loop.en.svg" alt="The loop: measure the box, decide how much heat is needed, heat or cool, repeat every second" width="100%">

This is the *Temperature Control, Hard* problem from SARP-UW, a student team at the University of Washington. The box is a simulation, so there is no real hardware.

## 🧠 The idea in one picture

<img src="docs/assets/three-parts.en.svg" alt="P looks at the present error, I at the past, D at the trend" width="100%">

Added together, the three answers give the control signal. This method is called **PID** and is used in ovens, drones and cruise control. → [How it works](docs/how-it-works.md)

## 🚦 Where it stands

<img src="docs/assets/progress.en.svg" alt="Road with five steps, all finished" width="100%">

| | Measured in the simulation | Result |
| :-: | --- | --- |
| ✅ | 🎯 Average error after settling | 0.02 °C |
| ✅ | 📈 Highest point above 40 °C | 0.41 °C |
| ✅ | ⏱️ Time until it stays within 0.5 °C | 25 seconds |

## 🔍 Three things worth a look

- 🧮 **One number predicted on paper.** Holding 40 °C needs a control signal of 6.25. The simulation settles right there. → [The calculation](docs/how-it-works.md#why-the-signal-settles-at-625)
- 🧱 **A limit that stops overheating.** Without it the program "remembers" too much cold and heats far too long. → [Choosing the numbers](docs/tuning.md)
- 🔁 **Every chart can be repeated.** One script runs the real code and draws all curves again. → [`draw.py`](docs/assets/draw.py)

## 🗂️ What is in this repository

| <a href="src/README.md"><img src="docs/assets/folder-src.svg" alt="src" width="150"></a> | <a href="docs/README.md"><img src="docs/assets/folder-docs.svg" alt="docs" width="150"></a> |
| :-: | :-: |
| **[`src/`](src/README.md)** | **[`docs/`](docs/README.md)** |
| The controller and the simulated box | How it works, how the numbers were chosen, the original problem |

## 🤝 Who made what

| Part | Made by |
| --- | --- |
| `controller()` in `src/Controller.py` | Me |
| The rest of `src/Controller.py` (starter code and main loop) | SARP-UW |
| `src/Plant_Box.py`, the simulated box | SARP-UW. I only added a comment line at the top |
| The problem statement in `docs/problem/` | SARP-UW |
| Explanations, pictures and charts | This project |

## ▶️ Try it

```bash
pip install matplotlib
python src/Controller.py
```

A window opens and draws the temperature live. Close it by pressing `Ctrl` + `C` in the terminal.
