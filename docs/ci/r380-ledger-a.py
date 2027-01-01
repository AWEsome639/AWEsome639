#!/usr/bin/env python3
"""Round 380 台账 A：核对单接 Round 379 段，短链总账的时点句、页面合计与三行现量一并更新。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
INV = ROOT / 'docs/shortlink-inventory.md'

SEC = """### Round 379

索引两页 `8189538`（载荷 `88bb34e` 5,702、runner `85e68bb` 641）：补记页 183,922 → 185,805（第 374 行 1,035 字节、第 375 行 846 字节，各连换行 1,036 与 847），主索引 182,808 → 183,863（表体第 374 行 578 字节、第 375 行 478 字节，份数句「Round 36 到 Round 372，共三百三十八份」→「Round 36 到 Round 374，共三百四十份」，那一句短 3 字节）。

站点三页 `5101dfd`（载荷 `ee1a6e2` 8,499、runner `b978f56` 606）：`map.html` 151,198 → 152,494（第 373 行 605 字节、第 374 行 621 字节，表后那句链尾续「第 373 行是 Round 377 补的，第 374 行是 Round 378 补的，」共 68 字节），`now.html` 21,536 → 21,610（新卡 402 与 506 两张换掉第 374、373 两张 405 与 429，四卡 378–375；台账句仍 406 字节——份数句多一个汉字、补记字节少一个汉字，两笔抵掉），`index.html` 70,607 → 71,249（`Latest` 段 52,984 → 53,626，续 R377 与 R378 两段 642 字节，尾句改指 `round-378`、那行等长仍在 133）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 260 → 262（子串 384 → 386），`<table` 与 `</table>` 仍各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 378–375；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：481,275 → 483,287（三页 243,341 → 245,353，增 2,012 全出在这三页，其余十三页一个字节没动）。"""

TAIL = """Round 379 索引与站点两笔先后落地后合到 483,287（索引 `8189538`、站点 `5101dfd`）：`map.html` 接上第 373、374 两行（605 与 621 字节）到 152,494，表后那句链尾又续 68 字节，此后「表已排到第」仍只剩一处；`now.html` 新卡 402 与 506 两张换掉第 374、373 两张 405 与 429，四卡 378–375、台账句 406 字节持平，到 21,610；`index.html` 的 `Latest` 续 R377 与 R378 两段 642 字节、尾句改指 `round-378`，到 71,249。三页 243,341 → 245,353。短链处数这一轮没有动，仍是 267 处、逐页相加 232、去重 171。"""

REPL = [
    ('时点：Round 377（2027-01-02）', '时点：Round 379（2027-01-02）'),
    ('页面合计 481,275 字节', '页面合计 483,287 字节'),
    ('| `map.html` | 151,198 | 24 | 22 |', '| `map.html` | 152,494 | 24 | 22 |'),
    ('| `now.html` | 21,536 | 26 | 24 |', '| `now.html` | 21,610 | 26 | 24 |'),
    ('| `index.html` | 70,607 | 19 | 18 |', '| `index.html` | 71,249 | 19 | 18 |'),
]

pc = PC.read_text()
assert pc.count('十六页合计按现量相加：483,125 → 481,275（') == 1, '核对单末句不是 R377 那句'
assert pc.count('483,125') == 2, '核对单里 483,125 应住两枚（R375 句与 R377 句）'
assert pc.endswith('。\n\n'), '核对单尾不是「段\\n\\n」'
pc_new = pc.rstrip('\n') + '\n\n' + SEC + '\n\n'
assert pc_new.count('### Round 379') == 1
PC.write_text(pc_new)

inv = INV.read_text()
for old, new in REPL:
    assert inv.count(old) == 1, old
    inv = inv.replace(old, new)
assert inv.count('481,275') == 1, '短链总账里 481,275 应只剩历史句一枚'
assert inv.endswith('。\n\n'), '短链总账尾不是「段\\n\\n」'
inv_new = inv.rstrip('\n') + '\n\n' + TAIL + '\n\n'
INV.write_text(inv_new)

print('publish-checks', len(pc.encode()), '->', len(pc_new.encode()))
print('shortlink-inventory', len(inv.encode()), '->', len(inv_new.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
