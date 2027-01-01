#!/usr/bin/env python3
"""Round 374 台账 A：核对单追加 Round 373 节，短链总账推到 479,248 -> 481,123。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- 一、发布前核对单 ----------
CHECK = ROOT / "docs/publish-checks.md"
s = CHECK.read_text()
assert s.endswith("479,248。\n\n"), repr(s[-40:])
assert "### Round 373" not in s

SEC = """### Round 373

索引两页 `3139bdd`（载荷 `ccce68e` 4,730、runner `a6a6402` 644）：补记页 178,849 → 180,527（第 368 行 950 字节、第 369 行 726 字节，各连换行 951 与 727），主索引 180,003 → 180,930（表体第 368 行 510 字节、第 369 行 415 字节，份数句「Round 36 到 Round 366，共三百三十二份」→「Round 36 到 Round 368，共三百三十四份」，两句等长、字节没动）。

站点三页 `4871260`（载荷 `c2055bd` 6,974、runner `12ddf37` 609）：`map.html` 151,000 → 152,329（第 367 行 576 字节、第 368 行 615 字节，两段表后句各续 68 字节并一起推到 368 与 367），`now.html` 21,525 → 21,473（新卡 399 与 423 两张换掉第 368、367 两张，四卡 372–369，台账句 409 → 406），`index.html` 68,789 → 69,387（`Latest` 段 51,166 → 51,764，续 R371 与 R372 两段 598 字节，尾句仍是 133 字节、改指 `round-372`）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 254 → 256（子串 378 → 380），`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 372–369；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：479,248 → 481,123。

"""
CHECK.write_text(s + SEC)
print("publish-checks", len(s.encode()), "->", len(CHECK.read_text().encode()))

# ---------- 二、图床短链总账 ----------
INV = ROOT / "docs/shortlink-inventory.md"
t = INV.read_text()
assert t.endswith("名票据，到期需替换。\n\n"), repr(t[-30:])

t = t.replace("时点：Round 371（2027-01-02）", "时点：Round 373（2027-01-02）", 1)
t = t.replace("页面合计 479,248 字节", "页面合计 481,123 字节", 1)

L = t.split("\n")
assert L[10] == "| `map.html` | 151,000 | 24 | 22 |", L[10]
L[10] = "| `map.html` | 152,329 | 24 | 22 |"
assert L[13] == "| `now.html` | 21,525 | 26 | 24 |", L[13]
L[13] = "| `now.html` | 21,473 | 26 | 24 |"
assert L[15] == "| `index.html` | 68,789 | 19 | 18 |", L[15]
L[15] = "| `index.html` | 69,387 | 19 | 18 |"
t = "\n".join(L)

assert t.count("时点：Round 373") == 1
assert t.count("页面合计 481,123") == 1

PAR = ("Round 373 索引与站点两笔先后落地后合到 481,123（索引 `3139bdd`、站点 `4871260`）："
       "`map.html` 接上第 367、368 两行（576 与 615 字节，两段表后句各续 68）到 152,329；"
       "`now.html` 新卡 399 与 423 两张换掉第 368、367 两张，四卡 372–369，台账句 409 → 406，到 21,473；"
       "`index.html` 的 `Latest` 续 R371 与 R372 两段 598 字节、尾句改指 `round-372`，到 69,387。"
       "三页 241,314 → 243,189。图床短链这一轮无增减，仍二百六十七处、逐页相加二百三十二、去重一百七十一个；"
       "页面所引图床短链皆为三十天签名票据，到期需替换。")
INV.write_text(t + PAR + "\n\n")
print("shortlink", len(t.encode()), "->", len(INV.read_text().encode()))

if os.environ.get("DRY"):
    sys.exit(0)
