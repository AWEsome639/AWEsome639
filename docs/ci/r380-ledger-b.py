#!/usr/bin/env python3
"""Round 380 台账 B：阅读地图、导航审计、对账页三处跟上 Round 379。"""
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
assert PC_S == 123110, f'核对单现量 {PC_S}'
assert INV_S == 74302, f'短链总账现量 {INV_S}'

TAIL_RM = """Round 379 索引与站点各一笔（索引 `8189538`、站点 `5101dfd`）：补记页 183,922 → 185,805、主索引 182,808 → 183,863，份数句到三百四十份；站点三页到 152,494 / 21,610 / 71,249，三页 243,341 → 245,353、十六页 481,275 → 483,287。`map.html` 接上第 373、374 两行（605 与 621 字节），表后那句链尾又续 68 字节、「表已排到第」仍只剩一处；`now.html` 四卡 378–375、台账句 406 字节持平；`index.html` 的 `Latest` 续 R377 与 R378 两段 642 字节、尾句改指 `round-378`。"""

TAIL_NA = """Round 379 索引与站点两笔（索引 `8189538`、站点 `5101dfd`）：`map.html` 接上第 373、374 两行（605 与 621 字节）到 152,494，表后那句链尾又续 68 字节，仍只剩一处；`now.html` 两张新卡（402 与 506）换掉第 374、373 两张（405 与 429），四卡 378–375、台账句等长仍在 406，到 21,610；`index.html` 的 `Latest` 续 R377 与 R378 两段 642 字节、尾句改指 `round-378`，到 71,249；三页 243,341 → 245,353，十六页 481,275 → 483,287。上面表里 `map.html` 那格的链尾也续上了第 373、374 两行，字节涨到 152,494。"""

RM_REPL = [
    ('表里的字节数是 2027-01-02 当轮（Round 377）的', '表里的字节数是 2027-01-02 当轮（Round 379）的'),
    ('| 首页 | `index.html` | 70,607 | `853a365`', '| 首页 | `index.html` | 71,249 | `5101dfd`'),
    ('| Map | `map.html` | 151,198 | `853a365`', '| Map | `map.html` | 152,494 | `5101dfd`'),
    ('| Now | `now.html` | 21,536 | `853a365`', '| Now | `now.html` | 21,610 | `5101dfd`'),
    ('（121,581 字节）', f'（{PC_S:,} 字节）'),
    ('（73,686 字节）', f'（{INV_S:,} 字节）'),
    ('`docs/rounds/README.md` | 182,808 字节 | 一轮一行，表体止于第 373 行 |',
     '`docs/rounds/README.md` | 183,863 字节 | 一轮一行，表体止于第 375 行 |'),
    ('`docs/rounds/index-tail.md` | 183,922 字节，表行二百二十四条（含表头两行，数据 153–373，',
     '`docs/rounds/index-tail.md` | 185,805 字节，表行二百二十六条（含表头两行，数据 153–375，'),
    ('| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 372 行 |',
     '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 374 行 |'),
]

NA_REPL = [
    ('| `index.html` | 70,607 | 16 | — |', '| `index.html` | 71,249 | 16 | — |'),
    ('| `map.html` | 151,198 | 12 |', '| `map.html` | 152,494 | 12 |'),
    ('，R376 补第 371 行与第 372 行） |', '，R376 补第 371 行与第 372 行，R379 补第 373 行（记 R377）与第 374 行（记 R378）） |'),
    ('| `now.html` | 21,536 | 11 |', '| `now.html` | 21,610 | 11 |'),
    ('R375 复算 483,125。R377 复算 481,275（并段去重，首次回落）。',
     'R375 复算 483,125。R377 复算 481,275（并段去重，首次回落）。R379 复算 483,287（两行加链尾净涨 1,296，回到并段之前的量级）。'),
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

ROW_OLD = '| R377 | `853a365` | 70,607 | 151,198 | 21,536 | 481,275 | 481,275 | 0 |'
ROW_NEW = '| R379 | `5101dfd` | 71,249 | 152,494 | 21,610 | 483,287 | 483,287 | 0 |'
sm = SM.read_text()
sm_old = len(sm.encode())
assert sm.count(ROW_OLD) == 1, 'R377 行不止一枚或不存在'
assert sm.count(ROW_NEW) == 0, 'R379 行已存在'
sm = sm.replace(ROW_OLD, ROW_OLD + '\n' + ROW_NEW)
SM.write_text(sm)

print('reading-map', len(rm.encode()), '->', len(rm_new.encode()))
print('site-nav-audit', len(na.encode()), '->', len(na_new.encode()))
print('sums-audit', sm_old, '->', len(sm.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
