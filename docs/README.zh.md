<p align="right"><a href="README.md"><img src="assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 PID 温度控制](../README.zh.md)</sub>

# 📘 文档

| | 页面 | 内容 |
| :-: | --- | --- |
| 🧠 | [工作原理](how-it-works.zh.md) | P、I、D 各做什么，以及信号为什么会停在 6.25 |
| 🎛️ | [参数怎么选](tuning.zh.md) | 试过的每个数值和结果 |
| 📄 | [原始题目](problem/README.zh.md) | SARP-UW 给出的题目 |

## 📖 会遇到的词

| 词 | 意思 |
| --- | --- |
| **设定值** | 目标温度，这里是 40 °C |
| **误差** | 目标温度减去当前温度 |
| **超调** | 冲过目标多少度 |
| **稳定时间** | 多少秒之后一直保持在目标的 0.5 °C 以内 |
| **增益**（`Kp`、`Ki`、`Kd`） | 三个部分各自说话的音量 |

<sub>所有插图和曲线都由 [`assets/draw.py`](assets/draw.py) 生成，它运行的是真正的控制器。用 `python docs/assets/draw.py` 可以重新生成，同时会打印测得的数字。</sub>
