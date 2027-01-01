# -*- coding: utf-8 -*-
"""Round 303: ledgers B."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAP = os.path.join(ROOT, 'docs', 'reading-map.md')
AUDIT = os.path.join(ROOT, 'docs', 'site-nav-audit.md')

OLD_POINT = '2027-01-01 当轮（Round 302）'
NEW_POINT = '2027-01-01 当轮（Round 303）'
MAPROWS = [
    ('| 首页 | `index.html` | 30,633 | `2956518` |', '| 首页 | `index.html` | 31,117 | `d0aec04` |'),
    ('| Map | `map.html` | 85,284 | `2956518` |', '| Map | `map.html` | 86,175 | `d0aec04` |'),
    ('| Now | `now.html` | 21,782 | `2956518` |', '| Now | `now.html` | 21,827 | `d0aec04` |'),
]
OLD_MAIN = '| 主索引 | 同仓 `docs/rounds/README.md` | 107,815 字节 | 一轮一行，表体止于第 301 行 |'
NEW_MAIN = '| 主索引 | 同仓 `docs/rounds/README.md` | 108,950 字节 | 一轮一行，表体止于第 302 行 |'
OLD_TAIL = '| 补记 | 同仓 `docs/rounds/index-tail.md` | 93,240 字节，表行一百五十二条（含表头两行，数据 153–301，另有一行是第 225 行的归属订正） |'
NEW_TAIL = '| 补记 | 同仓 `docs/rounds/index-tail.md` | 94,577 字节，表行一百五十三条（含表头两行，数据 153–302，另有一行是第 225 行的归属订正） |'

RM_SEG = (
    'Round 303 又验了一遍，这回三处插入都没歪：补记页第 301 行之后先断言是空行，`map.html` 第 301 行之后先断言是 '
    '`    </table>`，`now.html` 三处同名的 `<ul class="now">` 靠次行的 `class="round" href` 认出卡片那一处，'
    '四卡两端再各断言一次。索引两页接上第 301 行、到 94,577 与 108,950（`6470827`），'
    '站点三页一笔到 86,175 / 21,827 / 31,117（`d0aec04`）——`now.html` 这回长 45 字节，四卡换 299–302，'
    '台账句同时换到 `round-302.md` / 一百五十三条 / 94,577 字节；四份描述型台账分两支收到十六页合计 '
    '375,633 → 377,053，其中核对单 38,573 → 39,436、短链总账 32,331 → 32,851（`6162dbe`）。'
)

s = open(MAP, encoding='utf-8').read()
assert s.count(OLD_POINT) == 1, 'point %d' % s.count(OLD_POINT)
s2 = s.replace(OLD_POINT, NEW_POINT)
for old, new in MAPROWS:
    assert s2.count(old) == 1, 'page row %d: %s' % (s2.count(old), old)
    s2 = s2.replace(old, new)
assert s2.count(OLD_MAIN) == 1 and s2.count(OLD_TAIL) == 1
s2 = s2.replace(OLD_MAIN, NEW_MAIN).replace(OLD_TAIL, NEW_TAIL)

OLD_NOTE = 'R302 补第 301 行）'
NEW_NOTE = 'R302 补第 301 行，R303 补第 302 行）'
AUROWS = [
    ('| `index.html` | 30,633 | 16 | — |', '| `index.html` | 31,117 | 16 | — |'),
    ('| `map.html` | 85,284 | 12 |', '| `map.html` | 86,175 | 12 |'),
    ('| `now.html` | 21,782 | 11 | — （首页写作 `./`） |', '| `now.html` | 21,827 | 11 | — （首页写作 `./`） |'),
]
OLD_SUM = 'R301 复算 374,162，R302 复算 375,633。'
NEW_SUM = 'R301 复算 374,162，R302 复算 375,633，R303 复算 377,053。'
AU_LAST = (
    '- R302（2027-01-01）：`map.html` 轮次表接上第 301 行、到 85,284（长 928 字节），'
    '`now.html` 的四张卡换到 298–301、到 21,782（这回长 42 字节，挤掉的第 297 张比新卡短），'
    '`index.html` 的 `Latest` 补 R301 一段、末句改指 `round-301`、到 30,633（三页同笔 `2956518`）；'
    '本表十六行的字节跟着换，nav 条数一处未动，仍是 11 与 16 两档。'
)
AU_NEW = (
    '- R303（2027-01-01）：`map.html` 轮次表接上第 302 行、到 86,175（长 891 字节），'
    '`now.html` 的四张卡换到 299–302、到 21,827（这回长 45 字节，台账句同时换到 `round-302.md` / '
    '一百五十三条 / 94,577 字节），`index.html` 的 `Latest` 补 R302 一段、末句改指 `round-302`、'
    '到 31,117（三页同笔 `d0aec04`）；本表十六行的字节跟着换，nav 条数一处未动，仍是 11 与 16 两档。'
)

a = open(AUDIT, encoding='utf-8').read()
assert a.count(OLD_NOTE) == 1, 'map note %d' % a.count(OLD_NOTE)
a2 = a.replace(OLD_NOTE, NEW_NOTE)
for old, new in AUROWS:
    assert a2.count(old) == 1, 'audit row %d: %s' % (a2.count(old), old)
    a2 = a2.replace(old, new)
assert a2.count(OLD_SUM) == 1, 'sum %d' % a2.count(OLD_SUM)
a2 = a2.replace(OLD_SUM, NEW_SUM)
assert a2.count(AU_LAST) == 1
a2 = a2.rstrip('\n') + '\n' + AU_NEW + '\n'

s2 = s2.rstrip('\n') + '\n\n' + RM_SEG + '\n'
assert s2.count('Round 303 又验了一遍') == 1

if os.environ.get('DRY'):
    print('rmap ', len(s.encode()), '->', len(s2.encode()))
    print('audit', len(a.encode()), '->', len(a2.encode()))
    sys.exit(0)

open(MAP, 'w', encoding='utf-8').write(s2)
open(AUDIT, 'w', encoding='utf-8').write(a2)
print('ok', len(s2.encode()), len(a2.encode()))
