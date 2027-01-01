import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / "docs" / "publish-checks.md"
INV = ROOT / "docs" / "shortlink-inventory.md"

CHAPTER = "\n".join([
    "### Round 383",
    "",
    "索引两页 `681bd37`（载荷 `19e45c3` 5,277、runner `722ef2f` 641）：补记页 187,609 → 189,470（第 378 行 1,010 字节、第 379 行 849 字节，各连换行 1,011 与 850，表体数据行二百二十五 → 二百二十七条），主索引 184,817 → 185,770（表体第 378 行 531 字节、第 379 行 420 字节，份数句「Round 36 到 Round 376，共三百四十二份」→「Round 36 到 Round 378，共三百四十四份」，那一句等长、字节没动）。",
    "",
    "站点三页 `1c1ca8f`（载荷 `5c85fc6` 7,578、runner `4e026e4` 606）：`map.html` 153,799 → 155,130（第 377 行 641 字节、第 378 行 620 字节，另将表后那句的首句从「表已排到第 376 行」改到「第 378 行」，链尾续「第 377 行是 Round 381 补的，第 378 行是 Round 382 补的，」共 68 字节），`now.html` 21,664 → 21,640（新卡 401 与 483 两张换掉第 377、378 两张 506 与 402，四卡 382–379；台账句仍 406 字节——两侧换掉的字恰好等长），`index.html` 71,868 → 72,486（`Latest` 段 54,245 → 54,863，续 R381 与 R382 两段 618 字节，尾句改指 `round-382`、那行等长仍在 133）。",
    "",
    "结构数照旧现量：`map.html` 行首 `<tr><td>` 264 → 266（子串 388 → 390），`<table` 与 `</table>` 仍各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 382–379；十六页的页面数与短链处数这一轮一个没动。",
    "",
    "十六页合计按现量相加：485,265 → 487,190（三页 247,331 → 249,256，增 1,925 全出在这三页，其余十三页一个字节没动；上一章把这处三页合计写成 247,342，比逐页相加多出 11，这一轮回核按逐页现量订正为 247,331）。",
])

BULLET = (
    "Round 383 索引与站点两笔先后落地后合到 487,190（索引 `681bd37`、站点 `1c1ca8f`）："
    "`map.html` 接上第 377、378 两行（641 与 620 字节）到 155,130，同轮将表后那句的首句从「表已排到第 376 行」修到「第 378 行」、链尾又续 68 字节；"
    "`now.html` 新卡 401 与 483 两张换掉第 377、378 两张 506 与 402，四卡 382–379、台账句 406 字节持平，到 21,640；"
    "`index.html` 的 `Latest` 续 R381 与 R382 两段 618 字节、尾句改指 `round-382`，到 72,486。"
    "三页 247,331 → 249,256。短链处数这一轮没有动，仍是 267 处、逐页相加 232、去重 171。"
)

REPL = [
    ("时点：Round 381（2027-01-02）", "时点：Round 383（2027-01-02）"),
    ("页面合计 485,265 字节", "页面合计 487,190 字节"),
    ("| `map.html` | 153,799 | 24 | 22 |", "| `map.html` | 155,130 | 24 | 22 |"),
    ("| `now.html` | 21,664 | 26 | 24 |", "| `now.html` | 21,640 | 26 | 24 |"),
    ("| `index.html` | 71,868 | 19 | 18 |", "| `index.html` | 72,486 | 19 | 18 |"),
]

pc = PC.read_text()
inv = INV.read_text()
pc_old = len(pc.encode())
inv_old = len(inv.encode())
assert pc_old == 124678, pc_old
assert inv_old == 75009, inv_old
assert pc.endswith("其余十三页一个字节没动）。\n\n"), "pc tail"
assert inv.endswith("去重 171。\n\n"), "inv tail"
assert pc.count("### Round 381") == 1, "pc head"
assert "### Round 383" not in pc, "383 already there"

for old, new in REPL:
    assert inv.count(old) == 1, old
    inv = inv.replace(old, new)

pc_new = pc.rstrip("\n") + "\n\n" + CHAPTER + "\n\n"
inv_new = inv.rstrip("\n") + "\n\n" + BULLET + "\n\n"

assert pc_new.endswith("订正为 247,331）。\n\n"), "pc new tail"
assert pc_new.count("### Round 383") == 1, "one chapter"
assert pc_new.count("### Round 381") == 1, "old chapter kept"
assert pc_new.count("247,342") == 2, "correction noted"
assert inv_new.endswith("去重 171。\n\n"), "inv new tail"
assert inv_new.count("时点：Round 383") == 1, "time point"
assert inv_new.count("页面合计 487,190 字节") == 1, "page sum"
assert "Round 383 索引与站点两笔先后落地后合到 487,190" in inv_new, "bullet"

pc_bytes = len(pc_new.encode())
inv_bytes = len(inv_new.encode())
print("publish-checks", pc_old, "->", pc_bytes, pc_bytes - pc_old)
print("shortlink-inventory", inv_old, "->", inv_bytes, inv_bytes - inv_old)

if os.environ.get("DRY") != "1":
    PC.write_text(pc_new)
    INV.write_text(inv_new)
    print("written")
