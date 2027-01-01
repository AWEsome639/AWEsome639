#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round 370 ledger B: reading-map.md + site-nav-audit.md + sums-audit.md.

Runs after ledger A in the same job, so the two ledger sizes are stat'ed
from disk instead of being written in by hand.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SI = ROOT / 'docs/shortlink-inventory.md'
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SU = ROOT / 'docs/rounds/sums-audit.md'

CARD = (
    'Round 369 三页一笔（`dd5412a`）：`map.html` 接上第 364 与 365 两行（533 与 528 字节，'
    '两段表后句各续 48 并一起推到 365 与 364）到 150,324；`now.html` 两张新卡（410 与 461）'
    '换掉 `round-364`、`round-363` 两张（385 与 520），四卡 368–365、台账句等长仍在 409，到 21,751；'
    '`index.html` 的 `Latest` 续 R367 与 R368 两段 646 字节、尾句同长换名，到 68,200；'
    '三页 238,504 → 240,275，十六页 476,438 → 478,209。'
)
ROW = '| R369 | `dd5412a` | 68,200 | 150,324 | 21,751 | 478,209 | 478,209 | 0 |'


def main():
    pc_size = PC.stat().st_size
    si_size = SI.stat().st_size
    pc_fmt = '{:,}'.format(pc_size)
    pc_txt = pc_fmt
    si_txt = '{:,}'.format(si_size)

    rm_old = RM.stat().st_size
    rm = RM.read_text(encoding='utf-8')
    L = rm.split('\n')
    assert L[4].startswith('表里的字节数是 2027-01-02 当轮（Round 367）'), L[4][:40]
    L[4] = L[4].replace('（Round 367）', '（Round 369）')
    assert L[12].startswith('| 首页 | `index.html` | 67,554 | `0df2e3e` |'), L[12][:40]
    L[12] = L[12].replace('| 67,554 | `0df2e3e` |', '| 68,200 | `dd5412a` |', 1)
    assert L[19].startswith('| Map | `map.html` | 149,165 | `0df2e3e` |'), L[19][:40]
    L[19] = L[19].replace('| 149,165 | `0df2e3e` |', '| 150,324 | `dd5412a` |', 1)
    assert L[20].startswith('| Now | `now.html` | 21,785 | `0df2e3e` |'), L[20][:40]
    L[20] = L[20].replace('| 21,785 | `0df2e3e` |', '| 21,751 | `dd5412a` |', 1)
    assert L[54].count('（115,262 字节）') == 1 and L[54].count('（70,317 字节）') == 1
    L[54] = L[54].replace('（115,262 字节）', '（%s 字节）' % pc_fmt)
    L[54] = L[54].replace('（70,317 字节）', '（%s 字节）' % si_txt)
    assert L[-2].startswith('Round 367 三页一笔') and L[-1] == '', L[-2][:30]
    seg = CARD + '五份描述型台账这一轮一并推到该截面：核对单到 %s、短链总账到 %s，本页与导航审计、对账页随后跟上。' % (pc_txt, si_txt)
    rm_new = '\n'.join(L[:-1]).rstrip('\n') + '\n\n' + seg + '\n'
    assert rm_new.count('Round 369 三页一笔') == 1
    assert rm_new.count('（Round 369）') == 1
    assert rm_new.endswith('随后跟上。\n')

    na_old = NA.stat().st_size
    na = NA.read_text(encoding='utf-8')
    A = na.split('\n')
    assert A[10] == '| `index.html` | 67,554 | 16 | — |', A[10]
    A[10] = '| `index.html` | 68,200 | 16 | — |'
    assert A[17].startswith('| `map.html` | 149,165 | 12 | — （'), A[17][:40]
    A[17] = A[17].replace('| `map.html` | 149,165 | 12 | — （', '| `map.html` | 150,324 | 12 | — （', 1)
    assert A[17].endswith('R367 补第 363 行） |'), A[17][-30:]
    A[17] = A[17][:-3] + '，R369 补第 364 行与第 365 行） |'
    assert A[20] == '| `now.html` | 21,785 | 11 | — （首页写作 `./`） |', A[20]
    A[20] = '| `now.html` | 21,751 | 11 | — （首页写作 `./`） |'
    assert A[55].endswith('R367 复算 476,438。'), A[55][-30:]
    A[55] = A[55] + 'R369 复算 478,209。'
    assert A[-2].startswith('Round 367 三页一笔') and A[-1] == '', A[-2][:30]
    na_new = '\n'.join(A[:-1]).rstrip('\n') + '\n\n' + CARD + '\n'
    assert na_new.count('Round 369 三页一笔') == 1
    assert na_new.count('476,438') == 3, na_new.count('476,438')
    assert na_new.endswith('476,438 → 478,209。\n')

    su_old = SU.stat().st_size
    su = SU.read_text(encoding='utf-8')
    U = su.split('\n')
    assert U[8].startswith('| 轮 | 提交 |'), U[8]
    assert U[61].startswith('| R367 | `0df2e3e` |'), U[61]
    assert U[62] == '' and U[60].startswith('| R366 |'), U[60]
    assert U.count('| R369 |') == 0
    U.insert(62, ROW)
    su_new = '\n'.join(U)
    assert su_new.count('| R369 |') == 1
    assert su_new.count('478,209') == 2, su_new.count('478,209')

    RM.write_text(rm_new, encoding='utf-8')
    NA.write_text(na_new, encoding='utf-8')
    SU.write_text(su_new, encoding='utf-8')
    print('reading-map.md %d -> %d' % (rm_old, len(rm_new.encode('utf-8'))))
    print('site-nav-audit.md %d -> %d' % (na_old, len(na_new.encode('utf-8'))))
    print('sums-audit.md %d -> %d' % (su_old, len(su_new.encode('utf-8'))))
    print('ledger A sizes read: publish-checks %d, shortlink %d' % (pc_size, si_size))
    if os.environ.get('DRY'):
        sys.exit(0)


if __name__ == '__main__':
    main()
