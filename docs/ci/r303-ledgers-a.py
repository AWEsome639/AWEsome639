# -*- coding: utf-8 -*-
"""Round 303: ledgers A."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHECKS = os.path.join(ROOT, 'docs', 'publish-checks.md')
LINKS = os.path.join(ROOT, 'docs', 'shortlink-inventory.md')

CHECK_SEG = """**插一行之前，先断言它的邻居。** Round 303 三处插入都一次准，靠的不是锚更细，是每条插入前后都多断言了一句邻行：补记页第 301 行之后必须是空行，`map.html` 第 301 行之后必须是 `    </table>`，`now.html` 那一处 `<ul class="now">` 的次行必须含 `class="round" href`。三处都中了，位置就不必再猜；同页三处同名 `<ul class="now">` 也就此分清——判据在下一行，不在这一行本身。

**卡片列的两端也断言一次。** 换四卡时先断言首卡是 `round-301.md`、末卡是 `round-298.md`，再删末卡、将新卡插在首行之后。两端都对，中间就不会多一张少一张。这一轮 `now.html` 只长 45 字节，是 891 与 484 之外最短的一笔，也是「四卡窗口的长短看四轮各自写了多少」的又一次现量。"""

OLD_POINT = '时点：Round 302（2027-01-01）'
NEW_POINT = '时点：Round 303（2027-01-01）'
OLD_TOTAL = '页面合计 375,633 字节。'
NEW_TOTAL = '页面合计 377,053 字节。'

ROWS = [
    ('| `map.html` | 85,284 | 24 | 22 |', '| `map.html` | 86,175 | 24 | 22 |'),
    ('| `now.html` | 21,782 | 26 | 24 |', '| `now.html` | 21,827 | 26 | 24 |'),
    ('| `index.html` | 30,633 | 19 | 18 |', '| `index.html` | 31,117 | 19 | 18 |'),
]

LAST_BULLET = '三页合计 374,162 → 375,633（+1,471）。短链仍二百六十七处，这一轮一张未增。'
NEW_BULLET = (
    '- Round 303 换数到 R303：`map.html` 接上第 302 行、表后句改到第 302 行并注明这一行是 R303 补的、'
    '到 86,175（长 891 字节）；`now.html` 的四张卡从 298–301 换到 299–302，台账句推到 `round-302.md` / '
    '二百六十七份 / 一百五十三条 / 94,577 字节、到 21,827（长 45 字节）；`index.html` 的 `Latest` 补 R302 一段、'
    '末句改指 `round-302`、到 31,117；三页合计 375,633 → 377,053（+1,420）。短链仍二百六十七处，这一轮一张未增。'
)

s = open(LINKS, encoding='utf-8').read()
assert s.count(OLD_POINT) == 1, 'point %d' % s.count(OLD_POINT)
assert s.count(OLD_TOTAL) == 1, 'total %d' % s.count(OLD_TOTAL)
s2 = s.replace(OLD_POINT, NEW_POINT).replace(OLD_TOTAL, NEW_TOTAL)
for old, new in ROWS:
    assert s2.count(old) == 1, 'row %d: %s' % (s2.count(old), old)
    s2 = s2.replace(old, new)
assert s2.count(LAST_BULLET) == 1
s2 = s2.rstrip('\n') + '\n' + NEW_BULLET + '\n'
assert s2.count(NEW_BULLET) == 1

c = open(CHECKS, encoding='utf-8').read()
assert '插一行之前' not in c
c2 = c.rstrip('\n') + '\n\n' + CHECK_SEG + '\n'
assert c2.count('插一行之前，先断言它的邻居') == 1

if os.environ.get('DRY'):
    print('checks', len(c.encode()), '->', len(c2.encode()))
    print('links ', len(s.encode()), '->', len(s2.encode()))
    sys.exit(0)

open(CHECKS, 'w', encoding='utf-8').write(c2)
open(LINKS, 'w', encoding='utf-8').write(s2)
print('ok', len(c2.encode()), len(s2.encode()))
