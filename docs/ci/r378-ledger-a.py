#!/usr/bin/env python3
"""Round 378 台账 A：核对单接 Round 377 段，短链总账的时点句、页面合计与三行现量一并更新。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
INV = ROOT / 'docs/shortlink-inventory.md'

SEC = """### Round 377

索引两页 `5f6217f`（载荷 `8965b08` 4,683、runner `afa9fb5` 644）：补记页 182,226 → 183,922（第 372 行 956 字节、第 373 行 738 字节，各连换行 957 与 739），主索引 181,869 → 182,808（表体第 372 行 516 字节、第 373 行 421 字节，份数句「Round 36 到 Round 370，共三百三十六份」→「Round 36 到 Round 372，共三百三十八份」，两句等长、字节没动）。

站点三页 `853a365`（载荷 `9d2b418` 7,282、runner `224ec38` 644）：`map.html` 153,664 → 151,198（第 371 行 576 字节、第 372 行 621 字节，另将两段重复的表后句按分句集合核过短段 ⊆ 长段后把短段整行删去 −3,733，留下那段行号推到 372、链尾续 68 字节），`now.html` 21,530 → 21,536（新卡 402 与 429 两张换掉第 374、373 两张 405 与 429，四卡 376–373，台账句 418 → 427），`index.html` 69,997 → 70,607（`Latest` 段 52,984 → 53,594，续 R375 与 R376 两段 610 字节、尾句改指 `round-376`）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 258 → 260（子串 382 → 384），`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 376–373；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：483,125 → 481,275（并段去重 −3,733 抵过两行与链尾之后净落 1,850，往下走的原因写在这里，免得下一轮当成丢字）。"""

TAIL = """Round 377 索引与站点两笔先后落地后合到 481,275（索引 `5f6217f`、站点 `853a365`）：`map.html` 接上第 371、372 两行（576 与 621 字节）到 151,198，同轮将两段重复的表后句并成一段——短段按分句集合核过 ⊆ 长段后整行删去（−3,733，含换行），留下那段链尾续 68 字节，此后「表已排到第」只剩一处；`now.html` 新卡 402 与 429 两张换掉第 374、373 两张 405 与 429，四卡 376–373、台账句 418 → 427，到 21,536；`index.html` 的 `Latest` 续 R375 与 R376 两段 610 字节、尾句改指 `round-376`，到 70,607。三页 245,191 → 243,341。这一轮的合计往下走，落点是去重，不是丢字。"""

REPL = [
    ('时点：Round 375（2027-01-02）', '时点：Round 377（2027-01-02）'),
    ('页面合计 483,125 字节', '页面合计 481,275 字节'),
    ('| `map.html` | 153,664 | 24 | 22 |', '| `map.html` | 151,198 | 24 | 22 |'),
    ('| `now.html` | 21,530 | 26 | 24 |', '| `now.html` | 21,536 | 26 | 24 |'),
    ('| `index.html` | 69,997 | 19 | 18 |', '| `index.html` | 70,607 | 19 | 18 |'),
]

pc = PC.read_text()
assert pc.count('十六页合计按现量相加：481,123 → 483,125。') == 1, '核对单末句不是 R375 那句'
assert pc.count('483,125') == 1, '核对单里 483,125 不止一枚'
assert pc.endswith('。\n\n'), '核对单尾不是「段\\n\\n」'
pc_new = pc.rstrip('\n') + '\n\n' + SEC + '\n\n'
assert pc_new.count('### Round 377') == 1
PC.write_text(pc_new)

inv = INV.read_text()
for old, new in REPL:
    assert inv.count(old) == 1, old
    inv = inv.replace(old, new)
assert inv.count('483,125') == 1, '短链总账里 483,125 应只剩历史句一枚'
assert inv.endswith('。\n\n'), '短链总账尾不是「段\\n\\n」'
inv_new = inv.rstrip('\n') + '\n\n' + TAIL + '\n\n'
INV.write_text(inv_new)

print('publish-checks', len(pc.encode()), '->', len(pc_new.encode()))
print('shortlink-inventory', len(inv.encode()), '->', len(inv_new.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
