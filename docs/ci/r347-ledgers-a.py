import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SI = ROOT / 'docs/shortlink-inventory.md'

P1 = ('Round 347 三页合计再长 1,816 字节：`map.html` 接上第 346 行（新行 1,046 字节、连换行 1,047，'
      '两段表后句各续一句并推到 346 与 345，各 34 字节、合 68），到 131,150（长 1,115）；'
      '`now.html` 四张卡从 345–342 换到 346–343，新卡 542 字节、挤掉的 342 那行 555，'
      '台账句五处换字相抵为零（406 对 406），净短 13，全页到 22,066；'
      '`index.html` 的 `Latest` 补 R346 一段（714 字节）、末句改指 `round-346`，到 57,567（长 714）；'
      '十六页合计 448,717。')

P2 = ('这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；'
      '段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第二十五轮。')

P3 = '另记索引两页落地 153,602 与 159,899，与干跑一字不差。'

P4 = ('这一轮的坑有四处。一是补记页那行又长了三十二字节（1,357 对 1,325），描述里多写两条坑、行就跟着长，'
      '行宽只能现量。二是 `map.html` 两段表后句的尾锚仍落在同一句「落点与一句话都取自」上，两段各住一枚，'
      '按行号分开改、改完在两段里各验一枚新句。三是 `now.html` 台账句这回五处换字后字节持平（406 对 406），'
      '页面净短 13 全由换卡出（542 对 555）——只看台账句会以为页面没动。'
      '四是「三百一十一份」在主索引里住两枚（份数句与表行）、补记页那行另有一枚，断言按一枚写会红。')

P5 = ('这一轮两处常数仍是现量：`map.html` 行数 604 → 605，以 `<tr><td>` 开头的行 233 → 234、'
      '同一串当子串 357 → 358。')

p = PC.read_text()
assert p.endswith('\n')
assert len(p.encode()) == 86083, len(p.encode())
assert p.count('Round 347') == 0
for frag in (P1, P2, P3, P4, P5):
    assert frag not in p
p2 = p.rstrip('\n') + '\n\n' + '\n\n'.join([P1, P2, P3, P4, P5]) + '\n'
assert p2.endswith(P5 + '\n')
assert p2.startswith(p.rstrip('\n'))

S1 = ('Round 347 三页再长 1,816 字节：`map.html` 接上第 346 行（新行 1,046 字节、连换行 1,047，'
      '两段表后句各续一句并推到 346 与 345，合 68），到 131,150（长 1,115）；'
      '`now.html` 四张卡从 345–342 换到 346–343，新卡 542 字节、挤掉的 342 那行 555，'
      '台账句五处换字相抵为零，净短 13，全页到 22,066；`index.html` 的 `Latest` 补 R346 一段'
      '并把末句改指 `round-346`，到 57,567（长 714）。三页 208,967 → 210,783，十六页 448,717。'
      '外链皆为三十天签名票据，到期需替换。')

s = SI.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 59507, len(s.encode())
assert s.count('446,901') == 2 and s.count('Round 346') == 2
assert s.count('448,717') == 0
S = s.split('\n')
assert S[2].startswith('时点：Round 346（2027-01-01）')
S[2] = S[2].replace('Round 346', 'Round 347', 1).replace('446,901', '448,717', 1)
assert '448,717' in S[2] and 'Round 347' in S[2]
assert S[10].startswith('| `map.html` | 130,035 |')
assert S[13].startswith('| `now.html` | 22,079 |')
assert S[15].startswith('| `index.html` | 56,853 |')
S[10] = S[10].replace('130,035', '131,150')
S[13] = S[13].replace('22,079', '22,066')
S[15] = S[15].replace('56,853', '57,567')
s2 = '\n'.join(S).rstrip('\n') + '\n\n' + S1 + '\n'
assert s2.count('448,717') == 2
assert s2.count('131,150') == 2 and s2.count('22,066') == 2 and s2.count('57,567') == 2
assert s2.count('446,901') == 1

print('publish-checks', 86083, '->', len(p2.encode()), [len(x.encode()) for x in (P1, P2, P3, P4, P5)])
print('shortlink', 59507, '->', len(s2.encode()), 'S1', len(S1.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(p2)
SI.write_text(s2)
