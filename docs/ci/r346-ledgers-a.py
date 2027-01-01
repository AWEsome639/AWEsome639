import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CHK = ROOT / 'docs/publish-checks.md'
SLK = ROOT / 'docs/shortlink-inventory.md'

P1 = ('Round 346 三页再长 1,769 字节：`map.html` 接上第 345 行（新行 1,019 字节、连换行 1,020，'
      '两段表后句各续一句并推到 345 与 344，各 34 字节、合 68），到 130,035（长 1,088）；'
      '`now.html` 四张卡从 344–341 换到 345–342，新卡 542 字节、挤掉的 341 那行 552，'
      '台账句里「十五万二千二百四十四」比「十五万零九百一十八」多一个汉字（+3），相抵净短 7，'
      '全页到 22,079；`index.html` 的 `Latest` 补 R345 一段（688 字节）、末句改指 `round-345`，'
      '到 56,853（长 688）。三页 207,198 → 208,967，十六页 446,901。')
P2 = ('这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；'
      '段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第二十四轮。')
P3 = '另记索引两页落地 152,244 与 158,689，与干跑一字不差。'
P4 = ('这一轮的坑有四处。一是补记页那行又长了四十九字节（1,325 对 1,276），描述里多写两条坑、'
      '行就跟着长，行宽只能现量。二是 `map.html` 两段表后句的尾锚仍落在同一句「落点与一句话都取自」上，'
      '两段各住一枚，按行号分开改、改完在两段里各验一枚新句。三是 `now.html` 台账句这回反过来朝长里走：'
      '「十五万二千二百四十四」比「十五万零九百一十八」多一个汉字，页面净短 7 里有 3 字节被它抵回。'
      '四是「三百一十份」在主索引里住两枚（份数句与表行）、补记页那行另有一枚，断言按一枚写会红。')
P5 = ('这一轮两处常数仍是现量：`map.html` 行数 603 → 604，以 `<tr><td>` 开头的行 232 → 233、'
      '同一串当子串 356 → 357。')

SLKP = ('Round 346 三页再长 1,769 字节：`map.html` 接上第 345 行（新行 1,019 字节、连换行 1,020，'
        '两段表后句各续一句并推到 345 与 344，合 68），到 130,035（长 1,088）；'
        '`now.html` 四张卡从 344–341 换到 345–342，新卡 542 字节、挤掉的 341 那行 552，'
        '台账句里「十五万二千二百四十四」比「十五万零九百一十八」多一个汉字（+3），相抵净短 7，'
        '全页到 22,079；`index.html` 的 `Latest` 补 R345 一段并把末句改指 `round-345`，到 56,853（长 688）。'
        '三页 207,198 → 208,967，十六页 446,901。外链皆为三十天签名票据，到期需替换。')

# --- publish-checks ---
c = CHK.read_text()
assert c.endswith('\n')
assert len(c.encode()) == 84328, len(c.encode())
assert 'Round 346' not in c
assert c.count('446,901') == 0
c2 = c.rstrip('\n')
for seg in (P1, P2, P3, P4, P5):
    c2 = c2 + '\n\n' + seg
c2 = c2 + '\n'
assert c2.count('Round 346') == 1
assert c2.count('446,901') == 1
assert c2.rstrip('\n').endswith('同一串当子串 356 → 357。')

# --- shortlink-inventory ---
s = SLK.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 58855, len(s.encode())
assert s.count('445,132') == 2
assert s.count('446,901') == 0
S = s.split('\n')
assert S[2].startswith('时点：Round 345（2027-01-01）。')
assert S[2].count('445,132') == 1
S[2] = S[2].replace('时点：Round 345（2027-01-01）。', '时点：Round 346（2027-01-01）。')
S[2] = S[2].replace('页面合计 445,132 字节', '页面合计 446,901 字节')
assert S[10] == '| `map.html` | 128,947 | 24 | 22 |', S[10]
assert S[13] == '| `now.html` | 22,086 | 26 | 24 |', S[13]
assert S[15] == '| `index.html` | 56,165 | 19 | 18 |', S[15]
S[10] = '| `map.html` | 130,035 | 24 | 22 |'
S[13] = '| `now.html` | 22,079 | 26 | 24 |'
S[15] = '| `index.html` | 56,853 | 19 | 18 |'
s2 = '\n'.join(S)
s2 = s2.rstrip('\n') + '\n\n' + SLKP + '\n'
assert s2.count('时点：Round 346（2027-01-01）。') == 1
assert s2.count('446,901') == 2
assert s2.count('130,035') == 2
assert s2.count('22,079') == 2
assert s2.count('56,853') == 2
assert s2.endswith('到期需替换。\n')

print('publish-checks', 84328, '->', len(c2.encode()))
print('shortlink', 58855, '->', len(s2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

CHK.write_text(c2)
SLK.write_text(s2)
