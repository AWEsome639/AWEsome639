import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / "docs" / "publish-checks.md"
INV = ROOT / "docs" / "shortlink-inventory.md"

CHAPTER = "\n".join([
    "### Round 385",
    "",
    "索引两页 `fbc92ae`（载荷 `d353582` 5,594、runner `47d0a10`）：补记页 189,470 → 191,301（第 380 行 976 字节、第 381 行 853 字节，各连换行 977 与 854，表体数据行二百二十七 → 二百二十九条），主索引 185,770 → 186,724（表体第 380 行 531 字节、第 381 行 421 字节，份数句「Round 36 到 Round 378，共三百四十四份」→「Round 36 到 Round 380，共三百四十六份」，那一句等长、字节没动）。缺章的那一轮：Round 384 只动五份台账、站点正文一个字节未动，按惯例不立章，故本章直接从 R383 跨到 R385。",
    "",
    "站点三页 `b3617e4`（载荷 `81f7b53` 7,647、runner `4102b35` 606）：`map.html` 155,130 → 156,462（第 379 行 641 字节、第 380 行 621 字节，另将表后那句的首句从「表已排到第 378 行」改到「第 380 行」，链尾续「第 379 行是 Round 383 补的，第 380 行是 Round 384 补的，」共 68 字节），`now.html` 21,640 → 21,640（新卡 402 与 483 两张换掉第 382、381 两张 401 与 483，四卡 384–381，一串换下换上新卡恰好等长、净零；台账句仍 406 字节——两侧换掉的字恰好等长），`index.html` 72,486 → 73,105（`Latest` 段 54,863 → 55,482，续 R383 与 R384 两段 619 字节，尾句改指 `round-384`、那行等长仍在 133）。",
    "",
    "结构数照旧现量：`map.html` 行首 `<tr><td>` 266 → 268（子串 390 → 392），`<table` 与 `</table>` 仍各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 384–381；十六页的页面数与短链处数这一轮一个没动。",
    "",
    "十六页合计按现量相加：487,190 → 489,141（三页 249,256 → 251,207，增 1,951 全出在这三页，其余十三页一个字节没动；这一轮 `now.html` 净零，是四卡互换恰好等长所致，不是漏改）。",
])

BULLET = (
    "Round 385 索引与站点两笔先后落地后合到 489,141（索引 `fbc92ae`、站点 `b3617e4`）："
    "`map.html` 接上第 379、380 两行（641 与 621 字节）到 156,462，同轮将表后那句的首句从「表已排到第 378 行」修到「第 380 行」、链尾又续 68 字节；"
    "`now.html` 新卡 402 与 483 两张换掉第 382、381 两张 401 与 483，四卡 384–381、台账句 406 字节持平，仍是 21,640；"
    "`index.html` 的 `Latest` 续 R383 与 R384 两段 619 字节、尾句改指 `round-384`，到 73,105。"
    "三页 249,256 → 251,207。短链处数这一轮没有动，仍是 267 处、逐页相加 232、去重 171。"
)

REPL = [
    ("时点：Round 383（2027-01-02）", "时点：Round 385（2027-01-02）"),
    ("页面合计 487,190 字节", "页面合计 489,141 字节"),
    ("| `map.html` | 155,130 | 24 | 22 |", "| `map.html` | 156,462 | 24 | 22 |"),
    ("| `index.html` | 72,486 | 19 | 18 |", "| `index.html` | 73,105 | 19 | 18 |"),
]

pc = PC.read_text()
inv = INV.read_text()
pc_old = len(pc.encode())
inv_old = len(inv.encode())
assert pc_old == 126433, pc_old
assert inv_old == 75656, inv_old
assert pc.endswith("这一轮回核按逐页现量订正为 247,331）。\n\n"), "pc tail"
assert inv.endswith("去重 171。\n\n"), "inv tail"
assert pc.count("### Round 383") == 1, "pc head"
assert "### Round 385" not in pc, "385 already there"
assert "| `now.html` | 21,640 | 26 | 24 |" in inv, "now row"

for old, new in REPL:
    assert inv.count(old) == 1, old
    inv = inv.replace(old, new)

pc_new = pc.rstrip("\n") + "\n\n" + CHAPTER + "\n\n"
inv_new = inv.rstrip("\n") + "\n\n" + BULLET + "\n\n"

assert pc_new.endswith("不是漏改）。\n\n"), "pc new tail"
assert pc_new.count("### Round 385") == 1, "one chapter"
assert pc_new.count("### Round 383") == 1, "old chapter kept"
assert pc_new.count("### Round 384") == 0, "no chapter for ledger-only round"
assert inv_new.endswith("去重 171。\n\n"), "inv new tail"
assert inv_new.count("时点：Round 385") == 1, "time point"
assert inv_new.count("页面合计 489,141 字节") == 1, "page sum"
assert "Round 385 索引与站点两笔先后落地后合到 489,141" in inv_new, "bullet"

pc_bytes = len(pc_new.encode())
inv_bytes = len(inv_new.encode())
print("publish-checks", pc_old, "->", pc_bytes, pc_bytes - pc_old)
print("shortlink-inventory", inv_old, "->", inv_bytes, inv_bytes - inv_old)
print("chapter bytes", len(CHAPTER.encode()), "bullet bytes", len(BULLET.encode()))

if os.environ.get("DRY") != "1":
    PC.write_text(pc_new)
    INV.write_text(inv_new)
    print("written")
