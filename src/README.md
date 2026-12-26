<p align="right"><a href="README.zh.md"><img src="../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 PID Temperature Control](../README.md)</sub>

# 💻 Code

Two files. One thinks, the other pretends to be the box.

| File | What it does | Made by |
| --- | --- | --- |
| 🧠 [`Controller.py`](Controller.py) | `controller()` receives the current temperature and the target and returns how strongly to heat (above 0) or cool (below 0). The loop below it repeats this every second | `controller()` by me, the loop by SARP-UW |
| 📦 [`Plant_Box.py`](Plant_Box.py) | A simulated glass box: it warms up slowly, loses heat to the room, has small random disturbances, and draws the live chart | SARP-UW, behaviour unchanged |

## The whole decision in five steps

1. **Error:** how many degrees are missing?
2. **Memory:** add that error to a running total, but never beyond 130.
3. **Trend:** how much did the error change since the last second?
4. **Add up:** `1.0 × error + 0.05 × memory + 5.0 × trend`
5. The result is the signal for the heat pump.

Why these numbers? → [Choosing the numbers](../docs/tuning.md)

> Both files have to stay in the same folder, because `Controller.py` loads `Plant_Box.py` from there.
