<p align="right"><a href="README.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 PID Temperature Control](../README.md)</sub>

# 📘 Docs

| | Page | What you find there |
| :-: | --- | --- |
| 🧠 | [How it works](how-it-works.md) | What P, I and D each do, and why the signal ends at 6.25 |
| 🎛️ | [Choosing the numbers](tuning.md) | Every value I tried and what happened |
| 📄 | [The original problem](problem/README.md) | The task as SARP-UW wrote it |

## 📖 Words you will meet

| Word | Meaning |
| --- | --- |
| **Set point** | The target, here 40 °C |
| **Error** | Target minus current temperature |
| **Overshoot** | How far it goes past the target |
| **Settling time** | Seconds until it stays within 0.5 °C of the target |
| **Gain** (`Kp`, `Ki`, `Kd`) | How loudly each of the three parts may speak |

<sub>All pictures and charts come from [`assets/draw.py`](assets/draw.py), which runs the real controller. Run it again with `python docs/assets/draw.py`; it also prints the measured numbers.</sub>
