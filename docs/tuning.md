<p align="right"><a href="tuning.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 PID Temperature Control](../README.md) › [📘 Docs](README.md)</sub>

# 🎛️ Choosing the numbers

> 💡 **In short:** I changed one number at a time and kept the value that reached 40 °C quickly without going far beyond it.

All tests use the same random disturbances, so any difference comes from the controller. "Settles" means: from this second on it stays within 0.5 °C.

## 1️⃣ `Kp = 1.0`: how strongly to react now

At the start 20 degrees are missing, so P alone gives a signal of 20. That warms the box at a sensible speed. Larger values overshoot badly.

## 2️⃣ `Ki = 0.05`: how fast to fill the gap

Tested with `Kp = 1`, without D and without a limit:

| `Ki` | Overshoot | Settles after | |
| ---: | ---: | ---: | --- |
| 0.01 | 0.09 °C | 320 s | 🐌 Far too slow |
| 0.02 | 0.77 °C | 124 s | 🐢 Slow |
| **0.05** | **4.91 °C** | **63 s** | ✅ Fastest; the overshoot is handled in the next steps |
| 0.10 | 10.12 °C | 119 s | 🔥 Overheats |

## 3️⃣ Limit `I_MAX = 130`: how much to remember

Holding 40 °C needs a memory of 125 ([why](how-it-works.md#why-the-signal-settles-at-625)). A limit of 130 leaves just enough room. This step alone cuts the overshoot from 4.91 °C to 3.03 °C.

## 4️⃣ `Kd = 5.0`: how early to ease off

Tested with all of the above:

| `Kd` | Overshoot | Settles after | |
| ---: | ---: | ---: | --- |
| 0 | 3.03 °C | 63 s | |
| 2 | 1.59 °C | 63 s | |
| **5** | **0.41 °C** | **25 s** | ✅ Best balance |
| 10 | 0.24 °C | 42 s | Slower, and nervous about small disturbances |

## 🔁 Check it yourself

`python docs/assets/draw.py` repeats every test on this page and prints the same numbers. The limits of these results: they come from one simulated box and were tuned for 40 °C. A real box would need new tests.
