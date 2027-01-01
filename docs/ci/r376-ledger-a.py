#!/usr/bin/env python3
"""Round 376 台账 A：核对单追加 Round 375 节，短链总账推到 481,123 -> 483,125。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- 一、发布前核对单 ----------
CHECK = ROOT / "docs/publish-checks.md"
s = CHECK.read_text()
assert s.endswith("481,123。\n\n"), repr(s[-40:])
assert "### Round 375" not in s

SEC = """### Round 375

索引两页 `c5d30b0`（载荷 `819f32d` 4,686、runner `4f29b44` 638）：补记页 180,527 → 182,226（第 370 行 956 字节、第 371 行 741 字节，各连换行 957 与 742），主索引 180,930 → 181,869（表体第 370 行 516 字节、第 371 行 421 字节，份数句「Round 36 到 Round 368，共三百三十四份」→「Round 36 到 Round 370，共三百三十六份」，两句等长、字节没动）。

站点三页 `90b7df6`（载荷 `cce9d31` 6,971、runner `69db910` 602）：`map.html` 152,329 → 153,664（第 369 行 576 字节、第 370 行 621 字节，两段表后句各续 68 字节并分别推到 370 与 369），`now.html` 21,473 → 21,530（新卡 405 与 429 两张换掉第 370、369 两张 391 与 389，四卡 374–371，台账句 406 → 409），`index.html` 69,387 → 69,997（`Latest` 段 51,764 → 52,374，续 R373 与 R374 两段 610 字节，尾句仍是 133 字节、改指 `round-374`）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 256 → 258（子串 380 → 382），`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 374–371；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：481,123 → 483,125。

"""
CHECK.write_text(s + SEC)
print("publish-checks", len(s.encode()), "->", len(CHECK.read_text().encode()))

# ---------- 二、图床短链总账 ----------
INV = ROOT / "docs/shortlink-inventory.md"
t = INV.read_text()
assert t.endswith("名票据，到期需替换。\n\n"), repr(t[-30:])

t = t.replace("时点：Round 373（2027-01-02）", "时点：Round 375（2027-01-02）", 1)
t = t.replace("页面合计 481,123 字节", "页面合计 483,125 字节", 1)

L = t.split("\n")
assert L[10] == "| `map.html` | 152,329 | 24 | 22 |", L[10]
L[10] = "| `map.html` | 153,664 | 24 | 22 |"
assert L[13] == "| `now.html` | 21,473 | 26 | 24 |", L[13]
L[13] = "| `now.html` | 21,530 | 26 | 24 |"
assert L[15] == "| `index.html` | 69,387 | 19 | 18 |", L[15]
L[15] = "| `index.html` | 69,997 | 19 | 18 |"
t = "\n".join(L)

assert t.count("时点：Round 375") == 1
assert t.count("页面合计 483,125") == 1

PAR = ("Round 375 索引与站点两笔先后落地后合到 483,125（索引 `c5d30b0`、站点 `90b7df6`）："
       "`map.html` 接上第 369、370 两行（576 与 621 字节，两段表后句各续 68 并分别推到 370 与 369）到 153,664；"
       "`now.html` 新卡 405 与 429 两张换掉第 370、369 两张 391 与 389，四卡 374–371，台账句 406 → 409，到 21,530；"
       "`index.html` 的 `Latest` 续 R373 与 R374 两段 610 字节、尾句改指 `round-374`，到 69,997。"
       "三页 243,189 → 245,191。图床短链这一轮无增减，仍二百六十七处、逐页相加二百三十二、去重一百七十一个；"
       "页面所引图床短链皆为三十天签名票据，到期需替换。")
INV.write_text(t + PAR + "\n\n")
print("shortlink", len(t.encode()), "->", len(INV.read_text().encode()))

if os.environ.get("DRY"):
    sys.exit(0)
