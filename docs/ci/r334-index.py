import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def sub(s, pairs):
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return s


P = ROOT / "docs/rounds/index-tail.md"
s = P.read_text()
assert len(s.encode()) == 137050, len(s.encode())
L = s.split("\n")
k = [i for i, l in enumerate(L) if l.startswith("| 332 | 站点 ")]
assert len(k) == 1, k
assert L[k[0] + 1] == ""
n = sub(L[k[0]], [
    ("| 332 | 站点 ", "| 333 | 站点 "),
    ("round-332.md", "round-333.md"),
    ("索引两页接上第 331 行（补记页表行一百八十二 → 一百八十三条、主索引份数句推到 Round 332 / 二百九十七份）",
     "索引两页接上第 332 行（补记页表行一百八十三 → 一百八十四条、主索引份数句推到 Round 333 / 二百九十八份）"),
    ("map 补第 331 行、到 115,401，两段表后句一起推到 331 与 330",
     "map 补第 332 行、到 116,384，两段表后句一起推到 332 与 331"),
    ("now 四卡换 331–328、台账句到 `round-331.md` / 一百八十二条 / 十三万五千八百八十二字节 / 第 331 行、到 22,148",
     "now 四卡换 332–329、台账句到 `round-332.md` / 一百八十三条 / 十三万七千零五十字节 / 第 332 行、到 22,175"),
    ("首页 `Latest` 补 R331 一段、到 47,660", "首页 `Latest` 补 R332 一段、到 48,364"),
    ("四份描述型台账按现量口径收口到 423,143", "四份描述型台账按现量口径收口到 424,857"),
    ("另在对账页表末补 R332 一行", "另在对账页表末补 R333 一行"),
    ("这一轮的坑长在「滞后一轮」与「两把尺」上：站点的卡与 `Latest` 写的是上一轮的六笔、号得先在 `git log` 里存在，头版误填了一处占位符，只能追一笔修正载荷；map 里以 `<tr><td>` 开头的行按行首数与按子串数是两个数，混用第一句断言就红。",
     "这一轮的坑长在「照抄」与「常量」上：上一轮档案里写的尾句只当线索，`endswith` 得现读；同一个名字在页内出现几次也要现量，`round-331` 两处都在末行、改指之后归零；字节账按「新卡减被挤卡加台账句净长」三段拆，572 减 539 再减 6，净长 27。"),
])
L.insert(k[0] + 1, n)
out = "\n".join(L)
assert out.count("| 333 | 站点 ") == 1
assert out.count("423,143") == 1
print("tail", len(s.encode()), "->", len(out.encode()), "row", len(n.encode()))

SEG = (
    " Round 333 六笔数据、两仓：索引两页接上第 332 行、到 137,050 与 143,676（`c35aa70`），份数句到二百九十八份；"
    "站点三页一笔到 116,384 / 22,175 / 48,364（`cf29b36`），map 补第 332 行、两段表后句一起推到 332 与 331，now 四卡换 332–329；"
    "四份描述型台账按现量口径分两支收口到 424,857（`6fca24e` / `17e846d`），建档 5,374（`25035e5`），另在对账页表末补 R333 一行（`bc37758`）。"
    "另记：上一轮档案里的尾句只当线索，`endswith` 得现读；一个名字在页内出现几次也要现量，`round-331` 两处都在末行、改指之后归零；"
    "`now.html` 的字节账按「新卡减被挤卡加台账句净长」三段拆，572 减 539 再减 6，正好落 22,175。"
)

P2 = ROOT / "docs/rounds/README.md"
t = P2.read_text()
assert len(t.encode()) == 143676, len(t.encode())
R = t.split("\n")
assert R[18].startswith("Round 36 到 Round 332，共二百九十七份")
assert "Round 333 六笔" not in R[18]
R[18] = R[18].replace("Round 36 到 Round 332，共二百九十七份", "Round 36 到 Round 333，共二百九十八份") + SEG
k2 = [i for i, l in enumerate(R) if l.startswith("| 332 | 2027-01-01 | [round-332.md]")]
assert len(k2) == 1, k2
r2 = sub(R[k2[0]], [
    ("| 332 | 2027-01-01 | [round-332.md](round-332.md) |", "| 333 | 2027-01-01 | [round-333.md](round-333.md) |"),
    ("索引两页接上第 331 行：补记页 134,367 → 135,882、主索引 141,870 → 142,543、份数句到二百九十七份",
     "索引两页接上第 332 行：补记页 135,882 → 137,050、主索引 142,543 → 143,676、份数句到二百九十八份"),
    ("站点三页一笔：map 114,421 → 115,401、now 22,122 → 22,148、index 47,021 → 47,660；四份台账 68,223 / 51,607 / 93,093 / 46,422；十六页合计 423,143（现量口径）",
     "站点三页一笔：map 115,401 → 116,384、now 22,148 → 22,175、index 47,660 → 48,364；四份台账 69,261 / 52,050 / 93,741 / 47,210；十六页合计 424,857（现量口径）"),
    ("`40167e7` `7a3814c` `64aef11` `9aa2d3b` `136febe` `a58f2fd`",
     "`c35aa70` `cf29b36` `6fca24e` `17e846d` `25035e5` `bc37758`"),
])
R.insert(k2[0] + 1, r2)
out2 = "\n".join(R)
assert out2.count("| 333 | 2027-01-01 |") == 1
print("README", len(t.encode()), "->", len(out2.encode()), "seg", len(SEG.encode()), "row", len(r2.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

P.write_text(out)
P2.write_text(out2)
