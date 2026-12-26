<p align="right"><a href="how-it-works.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 PID Temperature Control](../README.md) › [📘 Docs](README.md)</sub>

# 🧠 How it works

> 💡 **In short:** every second the program asks three questions about the temperature and adds up the answers. That sum tells the heat pump what to do.

<img src="assets/three-parts.en.svg" alt="P looks at the present error, I at the past, D at the trend" width="100%">

## Why one question is not enough

<img src="assets/chart-steps.en.svg" alt="P only stops at 35 degrees, P plus I overshoots by 4.9 degrees, the final version stays within 0.41 degrees above the target" width="100%">

| Version | What happens | Why |
| --- | --- | --- |
| **P** | Stops at about 35 °C | Close to the target it heats less and less, while the box keeps losing heat |
| **P + I** | Reaches 40 °C but climbs 4.9 °C too high first | During the long climb it collects too much "missing heat" |
| **P + I + D with a limit** | Only 0.41 °C over, then steady | The limit keeps the memory small, and D eases off early |

## Why the signal settles at 6.25

Once the temperature is steady, nothing changes any more. That is enough to work out the signal by hand. `H` is the heater temperature, `u` the control signal; the other numbers come from the simulated box.

```text
Box steady:     0 = 0.08 (H - 40) + 0.02 (20 - 40)   →   H = 45 °C
Heater steady:  0 = 0.20 u - 0.05 (45 - 20)          →   u = 6.25
```

At that point P and D are close to zero, so I has to deliver all of it:

```text
0.05 × memory = 6.25   →   memory = 125
```

Nobody typed in the 125. The memory starts at 0 and arrives there by itself. The limit of **130** sits just above it: enough room to work, too little to overheat.

<sub>6.25 is a number inside the simulation, not 6.25 watts.</sub>
