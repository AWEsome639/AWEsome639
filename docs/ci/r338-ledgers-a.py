import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

P1 = 'Round 338 三页再长 1,735 字节：`map.html` 接上第 337 行（新行 990 字节、连换行 991，两段表后句各续 34），到 121,342（长 1,059）；`now.html` 四张卡从 336–333 换到 337–334，新卡 595 字节、挤掉的 333 那行 561，台账句五处替换净长正三，相抵净长三十七字节，全页到 22,185；`index.html` 的 `Latest` 补 R337 一段并将末句改指 `round-337`，到 51,727（长 639）。三页 193,519 → 195,254，十六页 431,453 → 433,188。'
P2 = '这一轮接的旧账还是 `map.html` 第 335 行：上一轮虽将「四卡换 334–330」改回了 334–331，可新行里的范围是拿上一行逐处替换出来的——大号换、小号不换，范围两头就一路偏着，连着三轮落错；这一轮起新行里的范围手写，不进替换。'
P3 = '另记索引两页落地 142,824 与 149,433，与干跑一字不差。'

p = PC.read_text()
assert len(p.encode()) == 74171, len(p.encode())
assert p.count('\n## ') == 7
assert p.endswith('另记索引两页落地 141,701 与 148,320，与干跑一字不差。\n')
pout = p.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n'
assert pout.count('433,188') == 1
assert pout.count('431,453') == 1

s = SL.read_text()
assert len(s.encode()) == 54283, len(s.encode())
assert s.count('431,453') == 2
SLl = s.split('\n')
assert SLl[2].count('Round 337') == 1
assert SLl[2].count('431,453') == 1
SLl[2] = SLl[2].replace('Round 337', 'Round 338').replace('431,453', '433,188')
assert SLl[10].startswith('| `map.html` | 120,283 |'), SLl[10]
SLl[10] = SLl[10].replace('120,283', '121,342')
assert SLl[13].startswith('| `now.html` | 22,148 |'), SLl[13]
SLl[13] = SLl[13].replace('22,148', '22,185')
assert SLl[15].startswith('| `index.html` | 51,088 |'), SLl[15]
SLl[15] = SLl[15].replace('51,088', '51,727')
assert SLl[-1] == ''
assert SLl[-2].startswith('Round 337 三页再长')
P7 = 'Round 338 三页再长 1,735 字节：`map.html` 接上第 337 行（新行 990 字节、连换行 991，两段表后句各续 34 字节），到 121,342（长 1,059）；`now.html` 四张卡从 336–333 换到 337–334，新卡 595 字节、挤掉的 333 那行 561，台账句五处替换净长正三字节，相抵净长三十七字节，全页到 22,185；`index.html` 的 `Latest` 补 R337 一段并将末句改指 `round-337`，到 51,727（长 639）。三页 193,519 → 195,254，十六页 433,188。'
SLl = SLl[:-1] + ['', P7, '']
sout = '\n'.join(SLl)
assert sout.count('433,188') == 2, sout.count('433,188')
assert sout.count('431,453') == 1
assert sout.count('Round 338') == 2

print('publish-checks', len(p.encode()), '->', len(pout.encode()))
print('shortlink-inventory', len(s.encode()), '->', len(sout.encode()), 'p7', len(P7.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(pout)
SL.write_text(sout)
