#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round 370 ledger A: publish-checks.md + shortlink-inventory.md.

Pushes the two descriptive ledgers from the Round 367 section to the
Round 369 section.  Runs inside the workflow after checkout, so every
path is resolved from this file.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SI = ROOT / 'docs/shortlink-inventory.md'

SEC = [
    '### Round 369',
    '',
    '索引两页 `9dbe83b`（载荷 `22d5b598` 5,310、runner `cb9b8ad` 564）：补记页 174,923 → 176,942（第 364 行 980 字节、第 365 行 1,037 字节，表行二百一十三 → 二百一十五条），主索引 178,221 → 179,094（表体第 364 行 459 字节、第 365 行 415 字节，份数句到「Round 36 到 Round 364，共三百三十份」）。',
    '',
    '站点三页 `dd5412a`（载荷 `ca78f022` 7,471、runner `b85a850` 535）：`map.html` 149,165 → 150,324（第 364 行 533 字节、第 365 行 528 字节，两段表后句各续 48 字节并一起推到 365 与 364），`now.html` 21,785 → 21,751（新卡两张 410 与 461 换掉 `round-364`、`round-363` 两张 385 与 520，四卡 368–365，台账句等长仍在 409），`index.html` 67,554 → 68,200（`Latest` 段 49,931 → 50,577，续 R367 与 R368 两段，尾句同长换名仍在 133）。三页合计 238,504 → 240,275。',
    '',
    '结构数照旧现量：`map.html` 行首 `<tr><td>` 251 → 253，`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 368–365；十六页的页面数与短链处数这一轮一个没动。',
    '',
    '十六页合计按现量相加：476,438 → 478,209。',
]

PARA = (
    'Round 369 三页一笔落地后合到 478,209（`dd5412a`）：`map.html` 接上第 364 与 365 两行'
    '（533 与 528 字节，两段表后句各续 48 并一起推到 365 与 364）到 150,324；'
    '`now.html` 两张新卡（410 与 461）换掉 `round-364`、`round-363` 两张（385 与 520），'
    '四卡 368–365，台账句等长仍在 409，到 21,751；`index.html` 的 `Latest` 续 R367 与 R368 两段 646 字节、'
    '尾句同长换名，到 68,200。三页 238,504 → 240,275。图床短链这一轮无增减，仍二百六十七处、'
    '逐页相加二百三十二、去重一百七十一个；页面里的外链皆为三十天签名票据，到期需替换。'
)


def main():
    pc_old = PC.stat().st_size
    pc = PC.read_text(encoding='utf-8')
    L = pc.split('\n')
    assert L[647] == '十六页合计按现量相加：475,250 → 476,438。', L[647]
    assert L[648] == '' and L[649] == '', (L[648], L[649])
    assert '### Round 369' not in pc
    pc_new = '\n'.join(L[:648]) + '\n\n' + '\n'.join(SEC) + '\n\n'
    assert pc_new.count('### Round 369') == 1
    assert pc_new.count('478,209') == 1, pc_new.count('478,209')
    assert pc_new.endswith('478,209。\n\n')

    si_old = SI.stat().st_size
    sh = SI.read_text(encoding='utf-8')
    M = sh.split('\n')
    assert M[2].startswith('时点：Round 367（2027-01-02）'), M[2][:40]
    assert M[2].count('页面合计 476,438 字节') == 1
    line2 = M[2].replace('Round 367（2027-01-02）', 'Round 369（2027-01-02）')
    line2 = line2.replace('页面合计 476,438 字节', '页面合计 478,209 字节')
    M[2] = line2
    assert '时点：Round 369（2027-01-02）' in M[2] and '页面合计 478,209 字节' in M[2]

    for old, new in (
        ('| `map.html` | 149,165 |', '| `map.html` | 150,324 |'),
        ('| `now.html` | 21,785 |', '| `now.html` | 21,751 |'),
        ('| `index.html` | 67,554 |', '| `index.html` | 68,200 |'),
    ):
        hits = [i for i, l in enumerate(M) if l.startswith(old)]
        assert len(hits) == 1, (old, hits)
        M[hits[0]] = new + M[hits[0]][len(old):]
    assert any(l.startswith('| `map.html` | 150,324 |') for l in M)
    assert any(l.startswith('| `now.html` | 21,751 |') for l in M)
    assert any(l.startswith('| `index.html` | 68,200 |') for l in M)
    assert M[-1] == '' and M[-2] == ''
    assert M[-3].startswith('Round 367 三页一笔')
    si_new = '\n'.join(M[:-2]).rstrip('\n') + '\n\n' + PARA + '\n\n'
    assert si_new.count('Round 369 三页一笔') == 1
    assert si_new.count('476,438') == 1, si_new.count('476,438')
    assert si_new.count('149,165') == 1

    PC.write_text(pc_new, encoding='utf-8')
    SI.write_text(si_new, encoding='utf-8')
    print('publish-checks.md %d -> %d' % (pc_old, len(pc_new.encode('utf-8'))))
    print('shortlink-inventory.md %d -> %d' % (si_old, len(si_new.encode('utf-8'))))
    if os.environ.get('DRY'):
        sys.exit(0)


if __name__ == '__main__':
    main()
