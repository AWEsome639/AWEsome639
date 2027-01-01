import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = (
    "这一轮三处常数先现量再写：`map.html` 里以 `<tr><td>` 开头的行上一轮二百二十一、插一行后二百二十二；"
    "同一串当子串数是三百四十五与三百四十六。`now.html` 里删掉 330 那张卡之后 `round-330.md` 全页归零；"
    "`index.html` 末行改指之后 `round-333` 归零、`round-344` 不存在，新名 `round-334` 恰两处。"
)
P2 = (
    "这一轮三页一共长 1,649 字节：`map.html` 接上第 334 行（新行 914 字节、两段表后句各续 34），"
    "另将第 333 行台账句的份数与字节改回一百八十三 / 137,050（短六字节），到 118,344；"
    "`now.html` 四张卡从 333–330 换到 334–331，新卡 552 字节、挤掉的 330 那行 588，台账句三处替换净长负三，相抵净短三十九字节，全页到 22,121；"
    "`index.html` 的 `Latest` 补 R334 一段并将末句改指 `round-334`，到 49,723（长 711）。三页 188,539 → 190,188，十六页 428,122。"
)
P3 = (
    "这一轮值得记的是「上一轮的错要当场认」：`map.html` 第 333 行台账句的份数与字节比它自己那一轮多记了一轮（一百八十四 / 138,218 应为一百八十三 / 137,050），"
    "这一轮一并改回；档案里写的真尾句照旧只当线索，`endswith` 现读。另记：读数不可用写稿时的估数，`page` 外那两页的字节也要在两笔数据提交上各量一次。"
)

PC = ROOT / "docs/publish-checks.md"
s = PC.read_text()
assert len(s.encode()) == 70547, len(s.encode())
assert s.endswith("一个名字在页内出现几次也得现量，`round-331` 那两处都在末行、改指之后一并归零。\n")
s2 = s.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
assert s2.count("这一轮三页一共长 1,649") == 1
print("publish-checks", len(s.encode()), "->", len(s2.encode()))

SL = ROOT / "docs/shortlink-inventory.md"
t = SL.read_text()
assert len(t.encode()) == 52557, len(t.encode())
L = t.split("\n")
assert L[2].startswith("时点：Round 334（2027-01-01）")
assert L[2].count("页面合计 426,473 字节") == 1
L[2] = L[2].replace("时点：Round 334（2027-01-01）", "时点：Round 335（2027-01-01）").replace("页面合计 426,473 字节", "页面合计 428,122 字节")
for k, old, new in [(10, "| `map.html` | 117,367 | 24 | 22 |", "| `map.html` | 118,344 | 24 | 22 |"),
                    (13, "| `now.html` | 22,160 | 26 | 24 |", "| `now.html` | 22,121 | 26 | 24 |"),
                    (15, "| `index.html` | 49,012 | 19 | 18 |", "| `index.html` | 49,723 | 19 | 18 |")]:
    assert L[k] == old, (k, L[k])
    L[k] = new
NEW = (
    "Round 335 三页再长 1,649 字节：`map.html` 接上第 334 行（新行 914 字节，两段表后句各续 34 字节），"
    "另将第 333 行台账句改回一百八十三条 / 137,050 字节（短六字节），到 118,344（长 977）；"
    "`now.html` 四张卡从 333–330 换到 334–331，新卡 552 字节、挤掉的 330 那行 588，台账句三处替换净长负三字节，相抵净短三十九字节，全页到 22,121；"
    "`index.html` 的 `Latest` 补 R334 一段、末句改指 `round-334`，到 49,723（长 711）。三页 188,539 → 190,188，十六页合计 426,473 → 428,122。"
)
t2 = "\n".join(L).rstrip("\n") + "\n\n" + NEW + "\n"
assert t2.count("428,122") == 2, t2.count("428,122")
assert t2.count("426,473") == 2, t2.count("426,473")
print("shortlink", len(t.encode()), "->", len(t2.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

PC.write_text(s2)
SL.write_text(t2)
