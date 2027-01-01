#!/usr/bin/env python3
"""Round 378 台账 B：阅读地图、导航审计、对账页三处跟上 Round 377，并顺手把阅读地图里停在 R360 的三格拉到现量。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SM = ROOT / 'docs/rounds/sums-audit.md'
PC = ROOT / 'docs/publish-checks.md'
INV = ROOT / 'docs/shortlink-inventory.md'

PC_S = len(PC.read_text().encode())
INV_S = len(INV.read_text().encode())
assert PC_S == 121581, f'核对单现量 {PC_S}'
assert INV_S == 73686, f'短链总账现量 {INV_S}'

TAIL_RM = """Round 377 索引与站点各一笔（索引 `5f6217f`、站点 `853a365`）：补记页 182,226 → 183,922、主索引 181,869 → 182,808，份数句到三百三十八份；站点三页到 151,198 / 21,536 / 70,607，三页 245,191 → 243,341、十六页 483,125 → 481,275。`map.html` 接上第 371、372 两行（576 与 621 字节），两段重复的表后句并成一段之后只剩一处（去重 −3,733、链尾 +68）；`now.html` 四卡 376–373、台账句 418 → 427；`index.html` 的 `Latest` 续 R375 与 R376 两段 610 字节、尾句改指 `round-376`。同轮这一页自己的五层表里，主索引、补记、落点顺序三格还停在 R360 截面，一并按现量拉到 182,808 / 183,922（表行二百二十四条、数据 153–373）/ 第 372 行。"""

TAIL_NA = """Round 377 索引与站点两笔（索引 `5f6217f`、站点 `853a365`）：`map.html` 接上第 371、372 两行（576 与 621 字节）到 151,198，同轮把两段重复的表后句并成一段——短段按分句集合核过 ⊆ 长段后整行删去 3,733 字节（含换行），留下那段行号推到 372、链尾续 68 字节，此后「表已排到第」只剩一处；`now.html` 两张新卡（402 与 429）换掉第 374、373 两张（405 与 429），四卡 376–373、台账句 418 → 427，到 21,536；`index.html` 的 `Latest` 续 R375 与 R376 两段 610 字节、尾句改指 `round-376`，到 70,607；三页 245,191 → 243,341，十六页 483,125 → 481,275。上面表里 `map.html` 那格的链尾也续上了第 371、372 两行，字节退到 151,198。"""

RM_REPL = [
    ('表里的字节数是 2027-01-02 当轮（Round 375）的', '表里的字节数是 2027-01-02 当轮（Round 377）的'),
    ('| 首页 | `index.html` | 69,997 | `90b7df6`', '| 首页 | `index.html` | 70,607 | `853a365`'),
    ('| Map | `map.html` | 153,664 | `90b7df6`', '| Map | `map.html` | 151,198 | `853a365`'),
    ('| Now | `now.html` | 21,530 | `90b7df6`', '| Now | `now.html` | 21,536 | `853a365`'),
    ('（120,108 字节）', f'（{PC_S:,} 字节）'),
    ('（72,967 字节）', f'（{INV_S:,} 字节）'),
    ('`docs/rounds/README.md` | 176,277 字节 | 一轮一行，表体止于第 359 行 |',
     '`docs/rounds/README.md` | 182,808 字节 | 一轮一行，表体止于第 373 行 |'),
    ('`docs/rounds/index-tail.md` | 169,656 字节，表行二百一十条（含表头两行，数据 153–359，',
     '`docs/rounds/index-tail.md` | 183,922 字节，表行二百二十四条（含表头两行，数据 153–373，'),
    ('| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 359 行 |',
     '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 372 行 |'),
]

NA_REPL = [
    ('| `index.html` | 69,997 | 16 | — |', '| `index.html` | 70,607 | 16 | — |'),
    ('| `map.html` | 153,664 | 12 |', '| `map.html` | 151,198 | 12 |'),
    ('，R375 补第 369 行与第 370 行） |', '，R375 补第 369 行与第 370 行，R376 补第 371 行与第 372 行） |'),
    ('| `now.html` | 21,530 | 11 |', '| `now.html` | 21,536 | 11 |'),
    ('R375 复算 483,125。', 'R375 复算 483,125。R377 复算 481,275（并段去重，首次回落）。'),
]

rm = RM.read_text()
for old, new in RM_REPL:
    assert rm.count(old) == 1, old
    rm = rm.replace(old, new)
assert rm.endswith('。\n') and not rm.endswith('\n\n'), '阅读地图尾不是单换行'
rm_new = rm.rstrip('\n') + '\n\n' + TAIL_RM + '\n'
RM.write_text(rm_new)

na = NA.read_text()
for old, new in NA_REPL:
    assert na.count(old) == 1, old
    na = na.replace(old, new)
assert na.endswith('。\n') and not na.endswith('\n\n'), '导航审计尾不是单换行'
na_new = na.rstrip('\n') + '\n\n' + TAIL_NA + '\n'
NA.write_text(na_new)

ROW_OLD = '| R375 | `90b7df6` | 69,997 | 153,664 | 21,530 | 483,125 | 483,125 | 0 |'
ROW_NEW = '| R377 | `853a365` | 70,607 | 151,198 | 21,536 | 481,275 | 481,275 | 0 |'
sm = SM.read_text()
assert sm.count(ROW_OLD) == 1, 'R375 行不止一枚或不存在'
sm = sm.replace(ROW_OLD, ROW_OLD + '\n' + ROW_NEW)
SM.write_text(sm)

print('reading-map', len(rm.encode()), '->', len(rm_new.encode()))
print('site-nav-audit', len(na.encode()), '->', len(na_new.encode()))
print('sums-audit', len(sm.encode()), '->', len(sm.encode()) + len(ROW_NEW) + 1)

if os.environ.get('DRY'):
    sys.exit(0)
