#!/usr/bin/env python3
"""Round 382 台账 A：核对单接 Round 381 段，短链总账的时点句、页面合计、三行现量与尾记一并更新。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
INV = ROOT / 'docs/shortlink-inventory.md'

SEC = """### Round 381

索引两页 `ac86a0e`（载荷 `269d6e7` 4,619、runner `acb398d` 641）：补记页 185,805 → 187,609（第 376 行 952 字节、第 377 行 850 字节，各连换行 953 与 851），主索引 183,863 → 184,817（表体第 376 行 528 字节、第 377 行 421 字节，份数句「Round 36 到 Round 374，共三百四十份」→「Round 36 到 Round 376，共三百四十二份」，那一句长 3 字节）。

站点三页 `4729689`（载荷 `033e2a7` 6,325、runner `862274e` 606）：`map.html` 152,494 → 153,799（第 375 行 614 字节、第 376 行 621 字节，另将表后那句的首句从「表已排到第 372 行」改到「第 376 行」，链尾续「第 375 行是 Round 379 补的，第 376 行是 Round 380 补的，」共 68 字节），`now.html` 21,610 → 21,664（新卡 402 与 483 两张换掉第 377、376 两张 429 与 402，四卡 380–377；台账句仍 406 字节——换掉的字与补上的字恰好等长），`index.html` 71,249 → 71,868（`Latest` 段 53,626 → 54,245，续 R379 与 R380 两段 619 字节，尾句改指 `round-380`、那行等长仍在 133）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 262 → 264（子串 386 → 388），`<table` 与 `</table>` 仍各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 380–377；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：483,287 → 485,265（三页 245,353 → 247,342，增 1,978 全出在这三页，其余十三页一个字节没动）。"""

TAIL = """Round 381 索引与站点两笔先后落地后合到 485,265（索引 `ac86a0e`、站点 `4729689`）：`map.html` 接上第 375、376 两行（614 与 621 字节）到 153,799，同轮将表后那句的首句从「表已排到第 372 行」修到「第 376 行」——这个数从 R377 并段起就一直落后表体两行，链尾又续 68 字节；`now.html` 新卡 402 与 483 两张换掉第 377、376 两张 429 与 402，四卡 380–377、台账句 406 字节持平，到 21,664；`index.html` 的 `Latest` 续 R379 与 R380 两段 619 字节、尾句改指 `round-380`，到 71,868。三页 245,353 → 247,342。短链处数这一轮没有动，仍是 267 处、逐页相加 232、去重 171。"""

REPL = [
    ('时点：Round 379（2027-01-02）', '时点：Round 381（2027-01-02）'),
    ('页面合计 483,287 字节', '页面合计 485,265 字节'),
    ('| `map.html` | 152,494 | 24 | 22 |', '| `map.html` | 153,799 | 24 | 22 |'),
    ('| `now.html` | 21,610 | 26 | 24 |', '| `now.html` | 21,664 | 26 | 24 |'),
    ('| `index.html` | 71,249 | 19 | 18 |', '| `index.html` | 71,868 | 19 | 18 |'),
]

pc = PC.read_text()
pc_old = len(pc.encode())
assert pc.count('### Round 379') == 1, '核对单末章不是 Round 379'
assert pc.count('十六页合计按现量相加：481,275 → 483,287（') == 1, '核对单末句不是 R379 那句'
assert pc.count('483,287') == 1, '核对单里 483,287 应只住一枚（R379 章）'
assert pc.endswith('。\n\n'), '核对单尾不是「段\\n\\n」'
pc_new = pc.rstrip('\n') + '\n\n' + SEC + '\n\n'
assert pc_new.count('### Round 381') == 1
PC.write_text(pc_new)

inv = INV.read_text()
inv_old = len(inv.encode())
for old, new in REPL:
    assert inv.count(old) == 1, old
    inv = inv.replace(old, new)
assert inv.count('481,275') == 1, '短链总账里 481,275 应只剩历史句一枚'
assert inv.endswith('。\n\n'), '短链总账尾不是「段\\n\n\\n」'
inv_new = inv.rstrip('\n') + '\n\n' + TAIL + '\n\n'
INV.write_text(inv_new)

print('publish-checks', pc_old, '->', len(pc_new.encode()))
print('shortlink-inventory', inv_old, '->', len(inv_new.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
