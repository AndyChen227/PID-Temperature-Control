<p align="right"><a href="README.md"><img src="../docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 PID 温度控制](../README.zh.md)</sub>

# 💻 代码

只有两个文件：一个负责思考，一个假装自己是那个箱子。

| 文件 | 做什么 | 作者 |
| --- | --- | --- |
| 🧠 [`Controller.py`](Controller.py) | `controller()` 拿到当前温度和目标温度，返回该用多大力度加热（大于 0）或制冷（小于 0）。下面的循环每秒重复一次 | `controller()` 是我写的，循环来自 SARP-UW |
| 📦 [`Plant_Box.py`](Plant_Box.py) | 模拟的玻璃箱：升温有延迟，会向房间散热，带一点随机干扰，并实时画出曲线 | SARP-UW，行为没有改动 |

## 整个决定只有五步

1. **误差**：还差多少度？
2. **记忆**：把误差加进累计值，但不超过 130。
3. **趋势**：和上一秒相比，误差变了多少？
4. **相加**：`1.0 × 误差 + 0.05 × 记忆 + 5.0 × 趋势`
5. 得到的结果就是给热泵的信号。

为什么是这几个数？→ [参数怎么选](../docs/tuning.zh.md)

> 两个文件必须放在同一个文件夹里，因为 `Controller.py` 会从那里加载 `Plant_Box.py`。
