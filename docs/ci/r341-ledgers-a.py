import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PUB = ROOT / 'docs/publish-checks.md'
SLI = ROOT / 'docs/shortlink-inventory.md'

P1 = '这一轮两处坑都在估数上：`map.html` 的行数头版写 599、真值 598；同页「第 339 行是 Round 340 补的」头版写一处、真值两处——上一轮的段里已续过一句，这一轮下面那段又续一句。'
P2 = '三页增量 1,091 加 5 加 623，得 1,719，十六页 436,577 → 438,296（`e56fc3f`）。`now.html` 只长五字节：新卡 596 换掉挤掉的 336 那行 597，台账句两处各长三字节。`index.html` 那一行顺手把上一轮丢的行首四空格补回来了，整行回到 133 字节。'
P3 = '这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第十九轮。'
P4 = '另记索引两页落地 146,186 与 152,877，与干跑一字不差。'

s = PUB.read_text()
assert len(s.encode()) == 76720, len(s.encode())
assert s.count('436,577') == 1, s.count('436,577')
assert s.count('438,296') == 0
assert s.count('434,879') == 2, s.count('434,879')
assert s.endswith('另记索引两页落地 145,099 与 151,737，与干跑一字不差。\n'), repr(s[-40:])
out = s.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n\n' + P4 + '\n'
assert out.count('438,296') == 1
assert out.count('436,577') == 2, out.count('436,577')
assert out.count('146,186') == 1
assert out.endswith('与干跑一字不差。\n')
print('publish-checks', len(s.encode()), '->', len(out.encode()))

t = SLI.read_text()
assert len(t.encode()) == 55845, len(t.encode())
assert t.count('436,577') == 2, t.count('436,577')
assert t.count('438,296') == 0
TL = t.split('\n')
assert TL[2].count('Round 340（2027-01-01）') == 1
assert TL[2].count('页面合计 436,577 字节') == 1
TL[2] = TL[2].replace('Round 340（2027-01-01）', 'Round 341（2027-01-01）').replace('页面合计 436,577 字节', '页面合计 438,296 字节')
for k, old, new in [(10, '123,503', '124,594'), (13, '22,180', '22,185'), (15, '52,960', '53,583')]:
    assert TL[k].count(old) == 1, (k, old)
    assert TL[k].startswith('| `'), TL[k][:8]
    TL[k] = TL[k].replace(old, new)
assert TL[-1] == ''
assert TL[-2].startswith('Round 340 三页再长')
SEC = 'Round 341 三页再长 1,719 字节：`map.html` 接上第 340 行（新行 1,022 字节、连换行 1,023，两段表后句各续一句并推到 340 与 339），到 124,594（长 1,091）；`now.html` 四张卡从 339–336 换到 340–337，新卡 596 字节、挤掉的 336 那行 597，台账句两处各长三字节、相抵净长五字节，全页到 22,185；`index.html` 的 `Latest` 补 R340 一段并将末句改指 `round-340`，同时补回上一轮丢的行首四空格，到 53,583（长 623）。三页 198,643 → 200,362，十六页 438,296。'
TL = TL[:-1] + [SEC, '']
outt = '\n'.join(TL)
assert outt.count('438,296') == 2, outt.count('438,296')
assert outt.count('436,577') == 1, outt.count('436,577')
assert outt.count('124,594') == 2
assert outt.count('22,185') == 2
assert outt.count('53,583') == 2
assert outt.count('198,643') == 1
assert outt.count('200,362') == 1
assert outt.endswith('\n')
print('shortlink-inventory', len(t.encode()), '->', len(outt.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PUB.write_text(out)
SLI.write_text(outt)
