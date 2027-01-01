import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

BULLET = "- Round 321 换数到 R321：`map.html` 接上第 320 行（新行 874 字节）、两段「表已排到第 N 行」各添一句（上一段并行句改到第 320 行并在串尾续「第 320 行是 Round 321 补的」、下一段改到第 319 行并续「第 319 行是 Round 320 补的」，各 34 字节），到 104,685（长 943 字节）；`now.html` 的四张卡从 315–318 换到 316–319，新卡 484 字节、挤掉的 316 那行 473，台账句里「一百七十条→一百七十一条」多三字节、「十一万八千四百六十八→十二万零一百零七」少六字节，相抵净短 3 字节，全页长 8 字节；`index.html` 的 `Latest` 补 R320 一段、末句改指 `round-320`、到 40,434（长 603）。三页合计 403,360 → 404,914（+1,554）。短链仍二百六十七处，这一轮一张未增。"

P1 = "**同一格里两种时态。** 索引那张表的一行，主语是上一轮做过什么，数字却是这一轮改完的字节：第 320 行写的是 R320 那六笔，`118,468 / 128,145` 却已经是 R321 落地之后的值；表行数也一样，写「一百七十 → 一百七十一条」时前一个数属于上一行、后一个数属于这一行。写这种格子之前先将两种时态各归其位，别让一句同时当两轮的账。"

P2 = "**兄弟段同步推进，不等于缺口消失。** 两段「表已排到第 N 行」连着两轮一起推（Round 320 推到 319 与 318、Round 321 推到 320 与 319），差一轮的缺口原样挂在页面上。同步推进只是不再扩大它；真要收口得整段重写成一段，而不是每轮再各续一句。"

P3 = "**删卡片按 href 全串认，不按轮次名认。** `now.html` 这一轮要挤掉 316 那张卡，而台账句里也可能写着同一个档案名（R306 记过反方向的那一次）。删之前用完整 href 串定位、再断言行数恰为一，比按 `<b>Round 316</b>` 找稳。"

# ---- 短链总账 ----
sp = ROOT / "docs/shortlink-inventory.md"
S0 = sp.read_text()
SL = S0.split("\n")
assert SL[2].startswith("时点：Round 320（2027-01-01）")
assert "页面合计 403,360 字节" in SL[2]
SL[2] = SL[2].replace("Round 320（2027-01-01）", "Round 321（2027-01-01）", 1)
SL[2] = SL[2].replace("页面合计 403,360 字节", "页面合计 404,914 字节", 1)
assert SL[10].startswith("| `map.html` | 103,742 |")
assert SL[13].startswith("| `now.html` | 21,787 |")
assert SL[15].startswith("| `index.html` | 39,831 |")
SL[10] = SL[10].replace("| 103,742 |", "| 104,685 |", 1)
SL[13] = SL[13].replace("| 21,787 |", "| 21,795 |", 1)
SL[15] = SL[15].replace("| 39,831 |", "| 40,434 |", 1)
assert SL[-1] == ""
while SL and SL[-1] == "":
    SL = SL[:-1]
SL.append(BULLET)
SL.append("")
S1 = "\n".join(SL)
assert S0.endswith("\n")
S1 = S1 if S1.endswith("\n") else S1 + "\n"
assert S1.count("| 104,685 |") == 1
assert S1.count("| 21,795 |") == 1
assert S1.count("| 40,434 |") == 1
assert S1.count("404,914 字节") == 1
assert S1.count("Round 321（2027-01-01）") == 1
assert S1.count(BULLET) == 1

# ---- 核对单 ----
pp = ROOT / "docs/publish-checks.md"
P0 = pp.read_text()
assert P0.endswith("\n")
P2s = P0.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
assert P2s.count(P1) == 1 and P2s.count(P2) == 1 and P2s.count(P3) == 1
assert P2s.endswith("\n")

print("shortlink", len(S0.encode()), "->", len(S1.encode()))
print("publish", len(P0.encode()), "->", len(P2s.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

sp.write_text(S1)
pp.write_text(P2s)
print("written")
