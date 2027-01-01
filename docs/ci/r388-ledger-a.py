import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / "docs" / "publish-checks.md"
INV = ROOT / "docs" / "shortlink-inventory.md"

CHAPTER = "\n".join([
    "### Round 387",
    "",
    "索引两页 `c2e5a37`（载荷 `6c601d4` 4,541、runner 627，载荷与 runner 同笔提交——`paths` 指 runner 自身路径也能触发，省了一笔 commit）：补记页 191,301 → 193,132（第 382 行 976 字节、第 383 行 853 字节，各连换行 977 与 854，表体数据行二百二十九 → 二百三十一条），主索引 186,724 → 187,678（表体第 382 行 531 字节、第 383 行 421 字节，份数句「Round 36 到 Round 380，共三百四十六份」→「Round 36 到 Round 382，共三百四十八份」，那一句四万零六百九十二字节，两侧等长、字节没动）。缺章的那一轮：Round 386 只动五份台账、站点正文一个字节未动，按惯例不立章，故本章直接从 R385 跨到 R387。",
    "",
    "站点三页 `c62cc14`（载荷 `71d84ce` 6,803、runner 599）：`map.html` 156,462 → 157,794（第 381 行 641 字节、第 382 行 621 字节，另将表后那句的首句从「表已排到第 380 行」改到「第 382 行」，链尾续「第 381 行是 Round 385 补的，第 382 行是 Round 386 补的，」共 68 字节，那一句 4,106 → 4,174），`now.html` 21,640 → 21,653（新卡 402 与 495 两张换掉第 382、381 两张 401 与 483，四卡 386–383，换下换上新卡净 +13；台账句仍 406 字节——两侧换掉的字恰好等长），`index.html` 73,105 → 73,724（`Latest` 段 55,482 → 56,101，续 R385 与 R386 两段 619 字节，尾句改指 `round-386`、那行等长仍在 133）。",
    "",
    "结构数照旧现量：`map.html` 行首 `<tr><td>` 268 → 270（子串 392 → 394），`<table` 与 `</table>` 仍各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 386–383；十六页的页面数与短链处数这一轮一个没动。",
    "",
    "十六页合计按现量相加：489,141 → 491,105（三页 251,207 → 253,171，增 1,964 全出在这三页：`map.html` 1,332、`now.html` 13、`index.html` 619，其余十三页一个字节没动；这一轮 `now.html` 不是净零——两张新卡不等长，净 +13）。",
])

BULLET = (
    "Round 387 索引与站点两笔先后落地后合到 491,105（索引 `c2e5a37`、站点 `c62cc14`）："
    "`map.html` 接上第 381、382 两行（641 与 621 字节）到 157,794，同轮将表后那句的首句从「表已排到第 380 行」修到「第 382 行」、链尾又续 68 字节；"
    "`now.html` 新卡 402 与 495 两张换掉第 382、381 两张 401 与 483，四卡 386–383、台账句 406 字节持平，到 21,653；"
    "`index.html` 的 `Latest` 续 R385 与 R386 两段 619 字节、尾句改指 `round-386`，到 73,724。"
    "三页 251,207 → 253,171。短链处数这一轮没有动，仍是 267 处、逐页相加 232、去重 171。"
)

REPL = [
    ("时点：Round 385（2027-01-02）", "时点：Round 387（2027-01-02）"),
    ("页面合计 489,141 字节", "页面合计 491,105 字节"),
    ("| `map.html` | 156,462 | 24 | 22 |", "| `map.html` | 157,794 | 24 | 22 |"),
    ("| `now.html` | 21,640 | 26 | 24 |", "| `now.html` | 21,653 | 26 | 24 |"),
    ("| `index.html` | 73,105 | 19 | 18 |", "| `index.html` | 73,724 | 19 | 18 |"),
]

pc = PC.read_text()
inv = INV.read_text()
pc_old = len(pc.encode())
inv_old = len(inv.encode())
assert pc_old == 128329, pc_old
assert inv_old == 76306, inv_old
assert pc.endswith("不是漏改）。\n\n"), "pc tail"
assert inv.endswith("去重 171。\n\n"), "inv tail"
assert pc.count("### Round 385") == 1, "pc head"
assert "### Round 387" not in pc, "387 already there"
assert "| `now.html` | 21,640 | 26 | 24 |" in inv, "now row"

for old, new in REPL:
    assert inv.count(old) == 1, old
    inv = inv.replace(old, new)

pc_new = pc.rstrip("\n") + "\n\n" + CHAPTER + "\n\n"
inv_new = inv.rstrip("\n") + "\n\n" + BULLET + "\n\n"

assert pc_new.endswith("净 +13）。\n\n"), "pc new tail"
assert pc_new.count("### Round 387") == 1, "one chapter"
assert pc_new.count("### Round 385") == 1, "old chapter kept"
assert pc_new.count("### Round 386") == 0, "no chapter for ledger-only round"
assert inv_new.endswith("去重 171。\n\n"), "inv new tail"
assert inv_new.count("时点：Round 387") == 1, "time point"
assert inv_new.count("页面合计 491,105 字节") == 1, "page sum"
assert "Round 387 索引与站点两笔先后落地后合到 491,105" in inv_new, "bullet"

pc_bytes = len(pc_new.encode())
inv_bytes = len(inv_new.encode())
print("publish-checks", pc_old, "->", pc_bytes, pc_bytes - pc_old)
print("shortlink-inventory", inv_old, "->", inv_bytes, inv_bytes - inv_old)
print("chapter bytes", len(CHAPTER.encode()), "bullet bytes", len(BULLET.encode()))

if os.environ.get("DRY") != "1":
    PC.write_text(pc_new)
    INV.write_text(inv_new)
    print("written")
