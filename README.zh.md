<p align="right"><a href="README.md"><img src="docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<div align="center">

# 🌡️ PID 温度控制

**一个让玻璃箱稳稳保持在 40 °C 的小程序**。<br>
太冷就加热，太热就制冷，并且自己找到“刚刚好”的力度。

![Python 3](https://img.shields.io/badge/Python-3-3776AB) ![在模拟中运行](https://img.shields.io/badge/%E8%BF%90%E8%A1%8C%E7%8E%AF%E5%A2%83-%E6%A8%A1%E6%8B%9F-5B6780) ![已完成](https://img.shields.io/badge/%E7%8A%B6%E6%80%81-%E5%B7%B2%E5%AE%8C%E6%88%90-27AE60)

<img src="docs/assets/chart-final.zh.svg" alt="一次真实运行：温度从 20 度升到 40 度，从第 25 秒起误差始终在 0.5 度以内" width="92%">

[📘 文档](docs/README.zh.md) &nbsp;·&nbsp; [🧠 工作原理](docs/how-it-works.zh.md) &nbsp;·&nbsp; [🎛️ 参数怎么选](docs/tuning.zh.md) &nbsp;·&nbsp; [💻 代码](src/README.zh.md)

</div>

## 👀 它做什么

一盆植物需要 40 °C，可是房间只有 20 °C，所以玻璃箱一直在散热。一直开最大火力又会把植物煮熟。这个程序每秒读一次温度计，然后决定该用多大力度加热或制冷。

<img src="docs/assets/loop.zh.svg" alt="循环：测量箱内温度，决定需要多少热量，加热或制冷，每秒重复" width="100%">

这是 SARP-UW（华盛顿大学的一个学生团队）的 *Temperature Control, Hard* 题目。箱子是模拟出来的，没有真实硬件。

## 🧠 一张图看懂思路

<img src="docs/assets/three-parts.zh.svg" alt="P 看现在的误差，I 看过去，D 看趋势" width="100%">

把三个答案加起来，就是控制信号。这种方法叫 **PID**，烤箱、无人机和汽车定速巡航都在用。→ [工作原理](docs/how-it-works.zh.md)

## 🚦 现在到哪了

<img src="docs/assets/progress.zh.svg" alt="五个步骤的路线图，全部完成" width="100%">

| | 在模拟中测到的 | 结果 |
| :-: | --- | --- |
| ✅ | 🎯 稳定之后的平均误差 | 0.02 °C |
| ✅ | 📈 最高冲过 40 °C 多少 | 0.41 °C |
| ✅ | ⏱️ 多久之后误差一直在 0.5 °C 以内 | 25 秒 |

## 🔍 三个值得一看的地方

- 🧮 **在纸上先算出来的数**。保持 40 °C 需要 6.25 的控制信号，模拟结果正好稳定在这里。→ [计算过程](docs/how-it-works.zh.md#为什么信号会停在-625)
- 🧱 **防止过热的上限**。没有它，程序会“记住”太多寒冷，加热过头。→ [参数怎么选](docs/tuning.zh.md)
- 🔁 **每张曲线图都能重做**。一个脚本运行真正的代码，把所有曲线重新画出来。→ [`draw.py`](docs/assets/draw.py)

## 🗂️ 仓库里有什么

| <a href="src/README.zh.md"><img src="docs/assets/folder-src.svg" alt="src" width="150"></a> | <a href="docs/README.zh.md"><img src="docs/assets/folder-docs.svg" alt="docs" width="150"></a> |
| :-: | :-: |
| **[`src/`](src/README.zh.md)** | **[`docs/`](docs/README.zh.md)** |
| 控制器和模拟的箱子 | 工作原理、参数怎么选、原始题目 |

## 🤝 哪些是谁做的

| 部分 | 作者 |
| --- | --- |
| `src/Controller.py` 里的 `controller()` | 我 |
| `src/Controller.py` 的其余部分（起始代码和主循环） | SARP-UW |
| `src/Plant_Box.py`，模拟的箱子 | SARP-UW，我只在开头加了一行注释 |
| `docs/problem/` 里的题目 | SARP-UW |
| 说明、插图和曲线图 | 本项目 |

## ▶️ 试一试

```bash
pip install matplotlib
python src/Controller.py
```

会弹出一个窗口，实时画出温度。想停止时，在终端里按 `Ctrl` + `C`。
