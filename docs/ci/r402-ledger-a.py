#!/usr/bin/env python3
"""Round 402 ledger payload A: publish-checks.md new chapter, shortlink-inventory.md timepoint/table/tail."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / "docs/publish-checks.md"
INV = ROOT / "docs/shortlink-inventory.md"
DRY = os.environ.get("DRY") == "1"

pc = PC.read_text()
inv = INV.read_text()

pc_old = len(pc.encode())
inv_old = len(inv.encode())
assert pc_old == 143667, pc_old
assert inv_old == 80541, inv_old

assert pc.count("### Round 401") == 0
assert pc.count("### Round 399") == 1
assert pc.endswith("\n\n"), repr(pc[-4:])
assert inv.endswith("\n\n"), repr(inv[-4:])

PC_CH = (
    "### Round 401\n"
    "\n"
    "索引两页 `731ca48`（载荷 `65a36d4`：`docs/ci/r401-index.py` 与 runner `.github/workflows/r401-index.yml` 同笔，"
    "`paths` 指 runner 自身路径）：补记页 204,596 → 206,573（第 396 行 1,056 字节、第 397 行 919 字节，"
    "各连换行 1,057 与 920，表体数据行二百四十三 → 二百四十五条），主索引 193,524 → 194,536"
    "（表体第 396 行 528 字节、第 397 行 479 字节，份数句「Round 36 到 Round 394，共三百六十份」→"
    "「Round 36 到 Round 396，共三百六十二份」，只多一个汉字）。补的是 R399 与 R400 两行："
    "前者索引与站点双笔、后者只动台账，所以第 397 行的文字比第 396 行短；两支载荷不能同笔，"
    "因为 `now.html` 的台账句要引用补记页的新字节。\n"
    "\n"
    "站点三页 `3c4f348`（载荷 `efd6917`，runner `.github/workflows/r401-site.yml` 与载荷同笔）："
    "`map.html` 165,661 → 166,952（第 395 行 557 字节、第 396 行 664 字节，各连换行 558 与 665，"
    "两行插在 `</table>` 之前、标签随两行从第 572 行下移到 574；表后那句首句从「表已排到第 394 行」"
    "改到「第 396 行」，链尾续「第 395 行是 Round 399 补的，第 396 行是 Round 400 补的，」共 68 字节），"
    "`now.html` 21,732 → 21,775（四张卡换到 400–397，新两张 446 与 496、被挤掉的两张合计 899，"
    "整组 +43；台账句五处替换长度全等，仍是 409 字节），`index.html` 77,477 → 78,108"
    "（`Latest` 段续 631 字节，尾句与 href 一并推到 `round-400`）。\n"
    "\n"
    "结构数照旧现量：`map.html` 的 `<tr><td>` 406 → 408，「表已排到第」仍只一处，"
    "`<table` 与 `</table>` 各四处；`now.html` 卡片仍四张，序为 400–397；"
    "十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。\n"
    "\n"
    "十六页合计按现量相加：502,804 → 504,769（三页 264,870 → 266,835，增 1,965："
    "`map.html` 1,291、`now.html` 43、`index.html` 631；其余十三页一个字节没动）。"
    "这一笔是十六页合计第一次过 504,000。\n"
    "\n"
)
pc_new = pc + PC_CH

IL = inv.split("\n")
assert IL[2].startswith("时点：Round 399（2027-01-02）。")
assert IL[2].count("页面合计 502,804 字节") == 1
IL[2] = IL[2].replace("时点：Round 399（2027-01-02）。", "时点：Round 401（2027-01-02）。", 1)
IL[2] = IL[2].replace("页面合计 502,804 字节", "页面合计 504,769 字节", 1)

assert IL[10] == "| `map.html` | 165,661 | 24 | 22 |", repr(IL[10])
IL[10] = "| `map.html` | 166,952 | 24 | 22 |"
assert IL[13] == "| `now.html` | 21,732 | 26 | 24 |", repr(IL[13])
IL[13] = "| `now.html` | 21,775 | 26 | 24 |"
assert IL[15] == "| `index.html` | 77,477 | 19 | 18 |", repr(IL[15])
IL[15] = "| `index.html` | 78,108 | 19 | 18 |"

assert IL[283].startswith("- Round 399 索引与站点两笔先后落地后合到 502,804"), IL[283][:40]
assert IL[284] == "", repr(IL[284])
INV_TAIL = (
    "- Round 401 索引与站点两笔先后落地后合到 504,769（索引 `731ca48`、站点 `3c4f348`）："
    "`map.html` 接上第 395、396 两行（557 与 664 字节）到 166,952，另续链尾 68 字节，"
    "`now.html` 四张卡换到 400–397、新两张 446 与 496 合起来比被挤掉的两张厚 43 字节、"
    "台账句五处替换等长仍是 409 字节，整页 +43 到 21,775，`index.html` 的 `Latest` 段续 631 字节到 78,108；"
    "处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。"
)
inv_new = "\n".join(IL[:284] + [INV_TAIL] + IL[284:])

pc_out = len(pc_new.encode())
inv_out = len(inv_new.encode())

if DRY:
    print("pc_out", pc_out, "delta", pc_out - pc_old)
    print("inv_out", inv_out, "delta", inv_out - inv_old)
    print("pc chapters", pc_new.count("### Round "))
else:
    assert pc_out == 145743, pc_out
    assert inv_out == 81062, inv_out
    PC.write_text(pc_new)
    INV.write_text(inv_new)
    print("wrote", pc_out, inv_out)
