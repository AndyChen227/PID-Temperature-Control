"""Runs the controller in the simulated box and draws every picture in this folder.

Run from anywhere:  python docs/assets/draw.py
Needs matplotlib, because src/Plant_Box.py imports it.

The curves are real runs of src/Controller.py and src/Plant_Box.py. The random
noise always starts from the same seed, so every run can be repeated exactly.
"""
import importlib
import math
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")          # no window needed
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import Controller
from Plant_Box import Plant_Box

HERE = Path(__file__).resolve().parent

INK, SOFT, LINE, PANEL = "#1F2A44", "#5B6780", "#C9D3E3", "#F6F9FE"
BLUE, GREEN, ORANGE, RED, STEEL = "#2F80ED", "#27AE60", "#F2994A", "#E5484D", "#AEB9CB"
FONT = "'Segoe UI',Roboto,'Helvetica Neue',Arial,'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif"


# ---------------------------------------------------------------- basic shapes

def text(x, y, s, size=18, color=INK, anchor="middle", bold=False):
    weight = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{weight}>{s}</text>'


def label(x, y, title, note, anchor="middle", color=INK):
    return text(x, y, title, 19, color, anchor, True) + text(x, y + 23, note, 16, SOFT, anchor)


def rect(x, y, w, h, fill, r=6, stroke="none", sw=2, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def circle(x, y, r, fill="none", stroke="none", sw=2, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def line(x1, y1, x2, y2, color=SOFT, sw=2, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'


def path(d, color=INK, sw=3, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def tick(x, y, s=1.0, color=GREEN):
    return circle(x, y, 13 * s, color) + path(f"M{x-6*s} {y} l{4.5*s} {5*s} l{8*s} {-9*s}", "#fff", 3 * s)


def cross(x, y, s=1.0, color=RED):
    return circle(x, y, 13 * s, color) + path(f"M{x-5*s} {y-5*s} l{10*s} {10*s} M{x+5*s} {y-5*s} l{-10*s} {10*s}", "#fff", 3 * s)


def arrow(x1, y1, x2, y2, color, sw=6):
    a = math.atan2(y2 - y1, x2 - x1)
    h = sw * 2.4
    bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    px, py = h * 0.7 * math.sin(a), -h * 0.7 * math.cos(a)
    head = f'<polygon points="{x2:.1f},{y2:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{color}"/>'
    return line(x1, y1, f"{bx:.1f}", f"{by:.1f}", color, sw) + head


def save(name, lang, w, h, title, body, panel=True):
    bg = rect(1, 1, w - 2, h - 2, PANEL, 18, LINE, 2) if panel else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
           f'font-family="{FONT}"><title>{title}</title>{bg}{body}</svg>\n')
    out = HERE / (f"{name}.{lang}.svg" if lang else f"{name}.svg")
    out.write_text(svg, encoding="utf-8", newline="\n")
    print("wrote", out.name)


def progress(lang, title, stops, here, say):
    """A road of milestones. Each stop is (line 1, line 2, "done" | "doing" | "todo")."""
    gap = 840 / (len(stops) - 1)
    b = rect(30, 98, 940, 44, "#46536E", 22) + line(56, 120, 944, 120, "#fff", 3, 'stroke-dasharray="16 14" opacity="0.55"')
    for i, (one, two, state) in enumerate(stops):
        x = round(80 + i * gap, 1)
        color = {"done": GREEN, "doing": ORANGE, "todo": LINE}[state]
        b += circle(x, 120, 31, PANEL) + circle(x, 120, 23, GREEN if state == "done" else "#fff", color, 7)
        if state == "done":
            b += path(f"M{x-10} 120 l7 8 l14 -16", "#fff", 5)
        elif state == "doing":
            b += "".join(circle(x + dx, 120, 3.5, ORANGE) for dx in (-10, 0, 10))
        ink = SOFT if state == "todo" else INK
        b += text(x, 178, one, 17, ink, bold=True) + text(x, 200, two, 17, ink, bold=True)
    x = round(80 + here * gap, 1)
    b += line(x, 82, x, 30, INK, 4) + path(f"M{x} 30 l34 11 l-34 11 z", ORANGE, 2, ORANGE)
    left = here > len(stops) / 2
    b += text(x - 16 if left else x + 46, 56, say, 20, INK, "end" if left else "start", True)
    save("progress", lang, 1000, 226, title, b)


def folder(name, color, inner):
    b = path("M30 52 q0 -14 14 -14 h52 l16 18 h84 q14 0 14 14 v84 q0 14 -14 14 h-152 q-14 0 -14 -14 z", color, 0, color)
    save(f"folder-{name}", "", 240, 190, name, b + rect(30, 70, 180, 98, "#fff", 14, color, 5) + inner, panel=False)


# ---------------------------------------------------------------- experiments

TARGET = 40.0


def run(control, steps, seed=0):
    """One closed-loop run at full speed. Returns temperatures and control signals."""
    random.seed(seed)
    box = Plant_Box()
    box.plot_temp(False)
    temps, signals = [], []
    for _ in range(steps):
        t = box.get_temp()
        u = control(t, TARGET)
        box.set_control_power(u)
        box.update_temp()
        temps.append(t)
        signals.append(u)
    return temps, signals


def pid(kp, ki, kd, limit=None):
    """The same formula as src/Controller.py, with adjustable numbers."""
    total, last = 0.0, None

    def control(temp, target):
        nonlocal total, last
        error = target - temp
        total += error
        if limit is not None:
            total = max(-limit, min(limit, total))
        change = 0.0 if last is None else error - last
        last = error
        return kp * error + ki * total + kd * change
    return control


def final():
    """A fresh copy of the real controller, with its memory cleared."""
    return importlib.reload(Controller).controller


def measure(temps):
    """Overshoot, seconds until it stays within 0.5 degrees, and the average error at the end."""
    settle = next((k for k in range(len(temps)) if all(abs(t - TARGET) <= 0.5 for t in temps[k:])), None)
    return max(0.0, max(temps) - TARGET), settle, sum(temps[-50:]) / 50 - TARGET


def report():
    assert run(final(), 500) == run(pid(1.0, 0.05, 5.0, 130.0), 500)
    print(f"{'experiment':<34}{'overshoot':>10}{'settles':>9}{'error':>8}")
    tests = [("P only", pid(1, 0, 0)), *((f"P+I        Ki={k}", pid(1, k, 0)) for k in (0.01, 0.02, 0.05, 0.10)),
             *((f"P+I+D+limit Kd={k}", pid(1, 0.05, k, 130)) for k in (0, 2, 5, 10)), ("src/Controller.py", final())]
    for name, control in tests:
        over, settle, error = measure(run(control, 500)[0])
        print(f"{name:<34}{over:>10.2f}{str(settle):>9}{error:>+8.2f}")



# ---------------------------------------------------------------- charts

def axes(x, y, w, h, xmax, ylo, yhi, xticks, yticks, unit=""):
    """Grid and tick labels. Returns the grid and a function that places a data point."""
    at = lambda a, b: (x + w * a / xmax, y + h - h * (b - ylo) / (yhi - ylo))
    b = ""
    for v in yticks:
        py = at(0, v)[1]
        b += line(x, f"{py:.1f}", x + w, f"{py:.1f}", "#E2E8F1", 1.5) + text(x - 12, f"{py+5:.1f}", f"{v}{unit}", 15, SOFT, "end")
    for v in xticks:
        b += text(f"{at(v, ylo)[0]:.1f}", y + h + 24, v, 15, SOFT)
    return b, at


def curve(at, values, color, sw=3):
    pts = " ".join("%.1f,%.1f" % at(i, v) for i, v in enumerate(values))
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'


def chart_final(lang):
    t = {"en": dict(title="One real run: the box warms from 20 to 40 degrees and stays there", a="Temperature in the box", b="Control signal (above 0 heats, below 0 cools)", goal="target 40 °C",
                    x="seconds", n="within 0.5 °C from second 25 on", hold="6.25 is what holding 40 °C needs"),
         "zh": dict(title="一次真实运行：箱内从 20 度升到 40 度并保持住", a="箱内温度", b="控制信号（大于 0 加热，小于 0 制冷）", goal="目标 40 °C",
                    x="秒", n="第 25 秒起，误差始终在 0.5 °C 以内", hold="保持 40 °C 需要 6.25")}[lang]
    temps, signals = run(final(), 181)
    settle = measure(run(final(), 500)[0])[1]
    b = text(80, 40, t["a"], 19, INK, "start", True)
    g, at = axes(80, 60, 880, 220, 180, 18, 44, [], (20, 30, 40), "°")
    b += rect(80, f"{at(0, 40.5)[1]:.1f}", 880, f"{at(0, 39.5)[1] - at(0, 40.5)[1]:.1f}", "#CFEBD9", 0) + g
    b += line(80, f"{at(0, 40)[1]:.1f}", 960, f"{at(0, 40)[1]:.1f}", SOFT, 1.5, 'stroke-dasharray="6 6"') + curve(at, temps, "#257de0")
    b += text(956, 82, t["goal"], 16, SOFT, "end")
    px, py = at(settle, temps[settle])
    b += circle(f"{px:.1f}", f"{py:.1f}", 6, "#257de0", "#fff", 2) + line(f"{px:.1f}", f"{py+10:.1f}", f"{px:.1f}", 150, SOFT, 1.5) + text(f"{px+8:.1f}", 160, t["n"], 17, INK, "start")
    b += text(80, 330, t["b"], 19, INK, "start", True)
    g, at = axes(80, 350, 880, 130, 180, -5, 25, range(0, 181, 30), (0, 10, 20))
    b += g + line(80, f"{at(0, 6.25)[1]:.1f}", 960, f"{at(0, 6.25)[1]:.1f}", SOFT, 1.5, 'stroke-dasharray="6 6"') + curve(at, signals, "#257de0", 2.5)
    b += text(956, 418, t["hold"], 16, SOFT, "end") + text(520, 530, t["x"], 16, SOFT)
    save("chart-final", lang, 1000, 550, t["title"], b)


def chart_steps(lang):
    t = {"en": dict(title="Three versions of the controller on the same simulated box", p="P only: stops short at about 35 °C", i="P + I: gets there, but shoots 4.9 °C too high",
                    d="P + I + D with limit: 0.4 °C over, then steady", goal="target 40 °C", x="seconds"),
         "zh": dict(title="同一个模拟箱子上的三个版本", p="只有 P：停在约 35 °C，到不了目标", i="P + I：能到目标，但冲高 4.9 °C",
                    d="P + I + D 加上限：只超 0.4 °C，然后平稳", goal="目标 40 °C", x="秒")}[lang]
    g, at = axes(80, 130, 880, 330, 120, 18, 47, range(0, 121, 20), (20, 25, 30, 35, 40, 45), "°")
    b = g + line(80, f"{at(0, 40)[1]:.1f}", 960, f"{at(0, 40)[1]:.1f}", SOFT, 1.5, 'stroke-dasharray="6 6"')
    for i, (key, color, control) in enumerate((("p", "#257de0", pid(1, 0, 0)), ("i", "#f47230", pid(1, 0.05, 0)), ("d", "#00b894", final()))):
        b += curve(at, run(control, 121)[0], color, 3.5 if key == "d" else 2.5)
        b += line(82, 34 + 28 * i, 112, 34 + 28 * i, color, 5) + text(124, 40 + 28 * i, t[key], 18, INK, "start", key == "d")
    b += text(956, f"{at(0, 33.4)[1]:.1f}", "P", 17, INK, "end", True) + text(f"{at(24, 0)[0]:.1f}", f"{at(0, 45.7)[1]:.1f}", "P + I", 17, INK, "start", True)
    b += text(956, f"{at(0, 41.3)[1]:.1f}", "P + I + D", 17, INK, "end", True) + text(520, 512, t["x"], 16, SOFT)
    save("chart-steps", lang, 1000, 530, t["title"], b)


# ---------------------------------------------------------------- pictures

def loop(lang):
    t = {"en": dict(title="The control loop: measure, decide, heat or cool, repeat every second", a=("1  Measure", ["thermometer reads", "the box"]), b=("2  Decide", ["my controller compares", "it with 40 °C"]),
                    c=("3  Act", ["heat pump warms", "or cools the box"]), again="again, once every second", box="glass box at 40 °C", room="room at 20 °C keeps cooling it"),
         "zh": dict(title="控制循环：测量、决定、加热或制冷，每秒重复一次", a=("1  测量", ["温度计读出", "箱内温度"]), b=("2  决定", ["我写的控制器", "把它和 40 °C 比较"]),
                    c=("3  执行", ["热泵给箱子", "加热或制冷"]), again="每秒重复一次", box="40 °C 的玻璃箱", room="20 °C 的房间一直在给它降温")}[lang]
    b = rect(40, 60, 190, 190, "#E8F7EE", 12, GREEN, 4) + path("M135 205 v-60 M135 170 q-34 -4 -38 -36 q34 0 38 36 M135 152 q32 -6 36 -36 q-34 2 -36 36", GREEN, 5, "#BFE6CC")
    b += path("M105 205 h60 l-8 32 h-44 z", "#A5673F", 3, "#C98A5E") + text(135, 282, t["box"], 18, INK, bold=True) + text(135, 306, t["room"], 15, SOFT)
    for i, (key, color) in enumerate((("a", BLUE), ("b", ORANGE), ("c", RED))):
        x = 290 + i * 236
        head, rows = t[key]
        b += rect(x, 90, 196, 130, "#fff", 14, color, 4) + text(x + 98, 126, head, 20, color, bold=True) + "".join(text(x + 98, 158 + 26 * k, r, 17) for k, r in enumerate(rows))
        b += arrow(x - 48 if i == 0 else x - 38, 155, x - 6, 155, INK, 5)
    b += path("M860 86 V34 H135 V46", INK, 5) + path("M126 42 l9 12 l9 -12", INK, 5) + rect(400, 20, 230, 28, PANEL, 4) + text(515, 41, t["again"], 17, SOFT)
    save("loop", lang, 1000, 326, t["title"], b)


def parts(lang):
    t = {"en": dict(title="P looks at now, I looks at the past, D looks at the trend", c=[("P: right now", "How far off am I?", "Far away: heat a lot.", "Close: heat a little."), ("I: the past", "Have I been off for long?", "Slowly adds what is", "missing until it fits."), ("D: the trend", "How fast is it changing?", "Rising quickly: ease off", "before reaching the target.")]),
         "zh": dict(title="P 看现在，I 看过去，D 看趋势", c=[("P：现在", "离目标还差多少？", "差得多就多加热，", "差得少就少加热。"), ("I：过去", "是不是一直没到？", "慢慢补上缺的那部分，", "直到刚好够。"), ("D：趋势", "变化有多快？", "升得太快时，", "没到目标就先松一点。")])}[lang]
    b = ""
    for i, ((h, q, a1, a2), color) in enumerate(zip(t["c"], (BLUE, GREEN, "#9B51E0"))):
        x = 30 + i * 320
        b += rect(x, 24, 300, 252, "#fff", 14, color, 4) + text(x + 150, 62, h, 22, color, bold=True)
        g = {0: path(f"M{x+60} 150 h180", LINE, 4) + line(x + 60, 95, x + 240, 95, SOFT, 2, 'stroke-dasharray="6 6"') + arrow(x + 150, 148, x + 150, 101, color, 5),
             1: path(f"M{x+60} 95 h180 V95 C{x+190} 97 {x+130} 105 {x+60} 150 z", "none", 0, "#CDEEDB") + path(f"M{x+60} 150 C{x+130} 105 {x+190} 97 {x+240} 95", color, 4) + line(x + 60, 95, x + 240, 95, SOFT, 2, 'stroke-dasharray="6 6"'),
             2: line(x + 60, 95, x + 240, 95, SOFT, 2, 'stroke-dasharray="6 6"') + path(f"M{x+60} 150 C{x+120} 148 {x+140} 130 {x+165} 112", LINE, 4) + arrow(x + 120, 146, x + 178, 103, color, 5)}[i]
        b += g + text(x + 150, 190, q, 19, INK, bold=True) + text(x + 150, 222, a1, 17, SOFT) + text(x + 150, 247, a2, 17, SOFT)
    save("three-parts", lang, 1000, 300, t["title"], b)


def road(lang):
    s = {"en": [("Heat by", "distance (P)"), ("Fill the", "gap (I)"), ("Cap the", "memory"), ("Ease off", "early (D)"), ("Tested and", "explained")],
         "zh": [("按差距", "加热（P）"), ("补上", "缺口（I）"), ("给累积量", "设上限"), ("提前", "松一点（D）"), ("测试", "并写清说明")]}[lang]
    progress(lang, {"en": "The steps of the project, all done", "zh": "项目的步骤，全部完成"}[lang], [(*a, "done") for a in s], 4, {"en": "Finished: holds 40 °C", "zh": "已完成：稳定在 40 °C"}[lang])


def folders():
    folder("src", GREEN, path("M90 98 l-22 21 l22 21 M150 98 l22 21 l-22 21 M130 92 l-20 54", GREEN, 8))
    folder("docs", BLUE, rect(62, 88, 52, 62, "#DCE9FD", 5) + rect(126, 88, 52, 62, "#DCE9FD", 5) + "".join(line(x, y, x + 32, y, BLUE, 4) for x in (72, 136) for y in (103, 118, 133)))


if __name__ == "__main__":
    report()
    for language in ("en", "zh"):
        for picture in (loop, parts, chart_steps, chart_final, road):
            picture(language)
    folders()
