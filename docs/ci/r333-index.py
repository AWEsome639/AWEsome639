import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

TAIL_ROW = (
    "| 332 | "
    "站点 `map.html`、`now.html`、`index.html`、`ci/`；"
    "主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、"
    "`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、"
    "`docs/rounds/round-332.md`、`docs/rounds/sums-audit.md` "
    "| 索引两页接上第 331 行（补记页表行一百八十二 → 一百八十三条、主索引份数句推到 Round 332 / 二百九十七份）；"
    "站点三页一笔：map 补第 331 行、到 115,401，两段表后句一起推到 331 与 330，"
    "now 四卡换 331–328、台账句到 `round-331.md` / 一百八十二条 / 十三万五千八百八十二字节 / 第 331 行、到 22,148，"
    "首页 `Latest` 补 R331 一段、到 47,660；四份描述型台账按现量口径收口到 423,143；末者建档，另在对账页表末补 R332 一行。"
    "这一轮的坑长在「滞后一轮」与「两把尺」上：站点的卡与 `Latest` 写的是上一轮的六笔、号得先在 `git log` 里存在，"
    "头版误填了一处占位符，只能追一笔修正载荷；map 里以 `<tr><td>` 开头的行按行首数与按子串数是两个数，混用第一句断言就红。 |"
)

MAIN_ROW = (
    "| 332 | 2027-01-01 | [round-332.md](round-332.md) | "
    "索引两页接上第 331 行：补记页 134,367 → 135,882、主索引 141,870 → 142,543、份数句到二百九十七份 | "
    "站点三页一笔：map 114,421 → 115,401、now 22,122 → 22,148、index 47,021 → 47,660；"
    "四份台账 68,223 / 51,607 / 93,093 / 46,422；十六页合计 423,143（现量口径） | "
    "`40167e7` `7a3814c` `64aef11` `9aa2d3b` `136febe` `a58f2fd` |"
)

TAIL_NOTE = (
    " Round 332 六笔数据、两仓：索引两页接上第 331 行、到 135,882 与 142,543（`40167e7`），份数句到二百九十六份；"
    "站点三页一笔到 115,401 / 22,148 / 47,660（`7a3814c`），map 补第 331 行、两段表后句一起推到 331 与 330，now 四卡换 331–328；"
    "四份描述型台账按现量口径分两支收口到 423,143（`64aef11` / `9aa2d3b`），建档 5,098（`136febe`），"
    "另在对账页表末补 R332 一行（`a58f2fd`）。另记：卡与 `Latest` 天然滞后一轮，写的是上一轮的六笔、号必须先已在 `git log` 里，"
    "`content` 里连一个占位符都不许出现——头版误填一处，只能追一笔修正载荷（`4a8a23f`）。"
)

# --- index-tail.md
p1 = ROOT / "docs/rounds/index-tail.md"
s1 = p1.read_text()
assert len(s1.encode()) == 135882, len(s1.encode())
assert s1.count("| 332 |") == 0
A = s1.split("\n")
i = [k for k, l in enumerate(A) if l.startswith("| 331 | 站点 ")]
assert len(i) == 1, i
k = i[0]
assert k == 190, k
assert A[191] == ""
A.insert(191, TAIL_ROW)
o1 = "\n".join(A)
assert o1.startswith(s1[:200])
assert o1.count("| 332 | 站点 ") == 1
assert o1.endswith("\n")

# --- rounds/README.md
p2 = ROOT / "docs/rounds/README.md"
s2 = p2.read_text()
assert len(s2.encode()) == 142543, len(s2.encode())
B = s2.split("\n")
assert B[18].count("Round 36 到 Round 331，共二百九十六份") == 1
B[18] = B[18].replace("Round 36 到 Round 331，共二百九十六份", "Round 36 到 Round 332，共二百九十七份")
assert B[18].endswith("此后每轮现量、不再沿用上一轮的常数。")
B[18] = B[18] + TAIL_NOTE
row = [k for k, l in enumerate(B) if l.startswith("| 331 | 2027-01-01 |")]
assert len(row) == 1 and row[0] == 317, row
assert B[318] == ""
B.insert(318, MAIN_ROW)
o2 = "\n".join(B)
assert o2.count("共二百九十七份") == 1
assert o2.count("共二百九十六份") == 0
assert o2.count("| 332 | 2027-01-01 |") == 1
assert o2.endswith("\n")

print("index-tail", len(s1.encode()), "->", len(o1.encode()), "row", len(TAIL_ROW.encode()))
print("README", len(s2.encode()), "->", len(o2.encode()), "row", len(MAIN_ROW.encode()), "note", len(TAIL_NOTE.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p1.write_text(o1)
p2.write_text(o2)
