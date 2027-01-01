#!/usr/bin/env python3
"""Round 382 台账 B：阅读地图、导航审计、对账页三处跟上 Round 381。"""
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
assert PC_S == 124678, f'核对单现量 {PC_S}'
assert INV_S == 75009, f'短链总账现量 {INV_S}'

TAIL_RM = """Round 381 索引与站点各一笔（索引 `ac86a0e`、站点 `4729689`）：补记页 185,805 → 187,609、主索引 183,863 → 184,817，份数句到三百四十二份；站点三页到 153,799 / 21,664 / 71,868，三页 245,353 → 247,342、十六页 483,287 → 485,265。`map.html` 接上第 375、376 两行（614 与 621 字节），同轮将表后那句的首句从「表已排到第 372 行」修到「第 376 行」、链尾又续 68 字节；`now.html` 四卡 380–377、台账句 406 字节持平；`index.html` 的 `Latest` 续 R379 与 R380 两段 619 字节、尾句改指 `round-380`。"""

TAIL_NA = """Round 381 索引与站点两笔（索引 `ac86a0e`、站点 `4729689`）：`map.html` 接上第 375、376 两行（614 与 621 字节）到 153,799，表后那句的首句也从「表已排到第 372 行」修到「第 376 行」、链尾续 68 字节，仍只剩一处；`now.html` 两张新卡（402 与 483）换掉第 377、376 两张（429 与 402），四卡 380–377、台账句等长仍在 406，到 21,664；`index.html` 的 `Latest` 续 R379 与 R380 两段 619 字节、尾句改指 `round-380`，到 71,868；三页 245,353 → 247,342，十六页 483,287 → 485,265。上面表里 `map.html` 那格的链尾也续上了第 375、376 两行，字节涨到 153,799。"""

RM_REPL = [
    ('表里的字节数是 2027-01-02 当轮（Round 379）的', '表里的字节数是 2027-01-02 当轮（Round 381）的'),
    ('| 首页 | `index.html` | 71,249 | `5101dfd`', '| 首页 | `index.html` | 71,868 | `4729689`'),
    ('| Map | `map.html` | 152,494 | `5101dfd`', '| Map | `map.html` | 153,799 | `4729689`'),
    ('| Now | `now.html` | 21,610 | `5101dfd`', '| Now | `now.html` | 21,664 | `4729689`'),
    ('（123,110 字节）', f'（{PC_S:,} 字节）'),
    ('（74,302 字节）', f'（{INV_S:,} 字节）'),
    ('`docs/rounds/README.md` | 183,863 字节 | 一轮一行，表体止于第 375 行 |',
     '`docs/rounds/README.md` | 184,817 字节 | 一轮一行，表体止于第 377 行 |'),
    ('`docs/rounds/index-tail.md` | 185,805 字节，表行二百二十六条（含表头两行，数据 153–375，',
     '`docs/rounds/index-tail.md` | 187,609 字节，表行二百二十八条（含表头两行，数据 153–377，'),
    ('| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 374 行 |',
     '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 376 行 |'),
]

NA_REPL = [
    ('| `index.html` | 71,249 | 16 | — |', '| `index.html` | 71,868 | 16 | — |'),
    ('| `map.html` | 152,494 | 12 |', '| `map.html` | 153,799 | 12 |'),
    ('，R376 补第 371 行与第 372 行，R379 补第 373 行（记 R377）与第 374 行（记 R378）） |',
     '，R376 补第 371 行与第 372 行，R379 补第 373 行（记 R377）与第 374 行（记 R378），R381 补第 375 行（记 R379）与第 376 行（记 R380）） |'),
    ('| `now.html` | 21,610 | 11 |', '| `now.html` | 21,664 | 11 |'),
    ('R375 复算 483,125。R377 复算 481,275（并段去重，首次回落）。R379 复算 483,287（两行加链尾净涨 1,296，回到并段之前的量级）。',
     'R375 复算 483,125。R377 复算 481,275（并段去重，首次回落）。R379 复算 483,287（两行加链尾净涨 1,296，回到并段之前的量级）。R381 复算 485,265（三页净涨 1,978：`map.html` 1,305、`now.html` 54、`index.html` 619）。'),
]

rm = RM.read_text()
rm_old = len(rm.encode())
for old, new in RM_REPL:
    assert rm.count(old) == 1, old
    rm = rm.replace(old, new)
assert rm.endswith('。\n') and not rm.endswith('\n\n'), '阅读地图尾不是单换行'
rm_new = rm.rstrip('\n') + '\n\n' + TAIL_RM + '\n'
RM.write_text(rm_new)

na = NA.read_text()
na_old = len(na.encode())
for old, new in NA_REPL:
    assert na.count(old) == 1, old
    na = na.replace(old, new)
assert na.endswith('。\n') and not na.endswith('\n\n'), '导航审计尾不是单换行'
na_new = na.rstrip('\n') + '\n\n' + TAIL_NA + '\n'
NA.write_text(na_new)

ROW_OLD = '| R379 | `5101dfd` | 71,249 | 152,494 | 21,610 | 483,287 | 483,287 | 0 |'
ROW_NEW = '| R381 | `4729689` | 71,868 | 153,799 | 21,664 | 485,265 | 485,265 | 0 |'
sm = SM.read_text()
sm_old = len(sm.encode())
assert sm.count(ROW_OLD) == 1, 'R379 行不止一枚或不存在'
assert sm.count(ROW_NEW) == 0, 'R381 行已存在'
sm = sm.replace(ROW_OLD, ROW_OLD + '\n' + ROW_NEW)
SM.write_text(sm)

print('reading-map', rm_old, '->', len(rm_new.encode()))
print('site-nav-audit', na_old, '->', len(na_new.encode()))
print('sums-audit', sm_old, '->', len(sm.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
