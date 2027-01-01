import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DRY = os.environ.get("DRY")

p = ROOT / "docs/reading-map.md"
s = p.read_text()
assert len(s.encode()) == 92439, len(s.encode())
L = s.split("\n")
assert L[4].count("Round 331") == 1
L[4] = L[4].replace("（Round 331）", "（Round 332）")

assert L[12] == "| 首页 | `index.html` | 47,021 | `9397ae5` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |", L[12]
L[12] = L[12].replace("| 47,021 | `9397ae5` |", "| 47,660 | `7a3814c` |")
assert L[19].startswith("| Map | `map.html` | 114,421 | `9397ae5` |"), L[19][:60]
L[19] = L[19].replace("| `map.html` | 114,421 | `9397ae5` |", "| `map.html` | 115,401 | `7a3814c` |", 1)
assert L[20].startswith("| Now | `now.html` | 22,122 | `9397ae5` |"), L[20][:60]
L[20] = L[20].replace("| `now.html` | 22,122 | `9397ae5` |", "| `now.html` | 22,148 | `7a3814c` |", 1)

assert L[50].count("141,870 字节") == 1
assert L[50].count("第 330 行") == 1
L[50] = L[50].replace("141,870 字节", "142,543 字节").replace("第 330 行", "第 331 行")
assert L[51].count("134,367 字节，表行一百八十一条") == 1
assert L[51].count("数据 153–330") == 1
L[51] = L[51].replace("134,367 字节，表行一百八十一条", "135,882 字节，表行一百八十二条").replace("数据 153–330", "数据 153–331")
assert L[52].count("表体止于第 330 行") == 1
L[52] = L[52].replace("表体止于第 330 行", "表体止于第 331 行")
assert L[54].count("67,022 字节") == 1
assert L[54].count("51,101 字节") == 1
L[54] = L[54].replace("67,022 字节", "68,223 字节").replace("51,101 字节", "51,607 字节")

P1 = (
    "站点三页这一轮到 115,401 / 22,148 / 47,660（`7a3814c`），十六页合计 423,143。"
    "`map.html` 接上第 331 行、两段表后句推到 331 与 330；`now.html` 四张卡从 326–329 换到 327–330，"
    "台账句换到 `round-331.md` / 二百九十六份 / 一百八十二条 / 135,882 字节 / 第 331 行；"
    "`index.html` 的 `Latest` 补 R331 一段、末句改指 `round-331`。"
)
P2 = (
    "索引两页这一轮也接上第 331 行：补记页 134,367 → 135,882、主索引 141,870 → 142,543（`40167e7`）。"
    "主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。"
)
L = L[:-1] + ["", P1, "", P2, ""]
out = "\n".join(L)
assert out.count("423,143") == 1
assert out.count("`7a3814c`") == 4
assert out.count("`40167e7`") == 1
assert out.count("`9397ae5`") == 1
print("reading-map", len(s.encode()), "->", len(out.encode()), "P1", len(P1.encode()), "P2", len(P2.encode()))

q = ROOT / "docs/site-nav-audit.md"
t = q.read_text()
assert len(t.encode()) == 45596, len(t.encode())
N = t.split("\n")
assert N[10] == "| `index.html` | 47,021 | 16 | — |", N[10]
N[10] = "| `index.html` | 47,660 | 16 | — |"
assert N[17].startswith("| `map.html` | 114,421 | 12 | — （"), N[17][:40]
assert N[17].count("R331 补第 330 行） |") == 1
N[17] = N[17].replace("| `map.html` | 114,421 |", "| `map.html` | 115,401 |", 1).replace(
    "R331 补第 330 行） |", "R331 补第 330 行，R332 补第 331 行） |", 1
)
assert N[20] == "| `now.html` | 22,122 | 11 | — （首页写作 `./`） |", N[20]
N[20] = "| `now.html` | 22,148 | 11 | — （首页写作 `./`） |"
assert N[55].count("R331 复算 421,498。") == 1
N[55] = N[55].replace("R331 复算 421,498。", "R331 复算 421,498。R332 复算 423,143。")
P5 = (
    "Round 332 三页一笔、两仓次序照旧：`map.html` 接上第 331 行（新行 911 字节，两段表后句各续 34 字节），"
    "`now.html` 四张卡从 326–329 换到 327–330、新卡 565 换掉 327 那行 539、台账句换到 `round-331.md` / "
    "二百九十六份 / 一百八十二条 / 135,882 字节 / 第 331 行，`index.html` 的 `Latest` 补 R331 一段、末句改指 `round-331`；"
    "三页 183,564 → 185,209。这一轮的常数按行首数与按子串数分了两把尺：以 `<tr><td>` 开头的行 218 → 219，"
    "同一串当子串数是 342 → 343，混用就红；删掉 327 卡之后 `round-327.md` 全页归零，上一轮那个一是卡里那一处。"
    "两支载荷的体积都与本机稿对过，索引那支 `cmp` 全等、站点那支体积也全等。"
)
N = N[:-1] + ["", P5, ""]
out2 = "\n".join(N)
assert out2.count("423,143") == 1
assert out2.count("R332 补第 331 行") == 1
assert out2.count("Round 332 三页一笔") == 1
print("nav-audit", len(t.encode()), "->", len(out2.encode()), "P5", len(P5.encode()))

if DRY:
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
