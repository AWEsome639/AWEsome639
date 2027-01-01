import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

P = [
 'Round 345 三页只长 1,625 字节：`map.html` 接上第 344 行（新行 1,010 字节、连换行 1,011，两段表后句各续一句并推到 344 与 343，各 34 字节、合 68），到 128,947（长 1,079）；`now.html` 四张卡从 343–340 换到 344–341，新卡 548 字节、挤掉的 340 那行 596，台账句里「十四万九千六百四十一」换「十五万零九百一十八」少一个汉字（−3），相抵净短五十一字节，全页到 22,086；`index.html` 的 `Latest` 补 R344 一段（597 字节）并将末句改指 `round-344`，到 56,165（长 597）。',
 '这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第二十三轮。',
 '另记索引两页落地 150,918 与 157,529，与干跑一字不差。',
 '这一轮的坑有四处。一是补记页那行又长了两百多字节（1,276 对 1,231），写的坑多了、行也长，行宽只能现量。二是 `map.html` 两段表后句这一回的尾锚仍落在同一句「落点与一句话都取自」上，两段各住一枚，按行号分开改、改完在两段里各验一枚新句。三是 `now.html` 台账句这回朝短里走：「十五万零九百一十八」比「十四万九千六百四十一」少一个汉字，页面净短五十一里有三字节出自它、四十八出自换卡。四是断言里的常数：「三百零九份」在主索引只住一枚（新段写的是三百零八份），上一轮按两枚写会红；新的合计在正文里住两枚，先现量再写。',
 '这一轮两处常数仍是现量：`map.html` 行数 602 → 603，以 `<tr><td>` 开头的行 231 → 232、同一串当子串 355 → 356。',
]

NEWPARA = ('Round 345 三页只长 1,625 字节：`map.html` 接上第 344 行（新行 1,010 字节、连换行 1,011，'
           '两段表后句各续一句并推到 344 与 343，合 68），到 128,947（长 1,079）；'
           '`now.html` 四张卡从 343–340 换到 344–341，新卡 548 字节、挤掉的 340 那行 596，'
           '台账句里「十五万零九百一十八」比「十四万九千六百四十一」少一个汉字（−3），'
           '相抵净短五十一字节，全页到 22,086；'
           '`index.html` 的 `Latest` 补 R344 一段并把末句改指 `round-344`，到 56,165（长 597）。'
           '三页 205,573 → 207,198，十六页 445,132。外链皆为三十天签名票据，到期需替换。')

s = PC.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 82532, len(s.encode())
assert s.rstrip('\n').endswith('以 `<tr><td>` 开头的行 230 → 231、同一串当子串 354 → 355。')
assert s.count('445,132') == 0
assert s.count('603') == 0
out = s.rstrip('\n') + '\n\n' + '\n\n'.join(P) + '\n'
assert out.endswith('。\n')
assert out.count('445,132') == 0
assert out.count('603') == 1, out.count('603')
print('publish-checks', 82532, '->', len(out.encode()))

t = SL.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 58188, len(t.encode())
L = t.split('\n')
assert L[2].startswith('时点：Round 344（2027-01-01）。')
assert L[2].count('443,507 字节') == 1
L[2] = L[2].replace('时点：Round 344（2027-01-01）。', '时点：Round 345（2027-01-01）。')
L[2] = L[2].replace('443,507 字节', '445,132 字节')
assert L[10] == '| `map.html` | 127,868 | 24 | 22 |'
assert L[13] == '| `now.html` | 22,137 | 26 | 24 |'
assert L[15] == '| `index.html` | 55,568 | 19 | 18 |'
L[10] = '| `map.html` | 128,947 | 24 | 22 |'
L[13] = '| `now.html` | 22,086 | 26 | 24 |'
L[15] = '| `index.html` | 56,165 | 19 | 18 |'
out2 = '\n'.join(L).rstrip('\n') + '\n\n' + NEWPARA + '\n'
assert out2.endswith('外链皆为三十天签名票据，到期需替换。\n')
assert out2.count('443,507') == 1, out2.count('443,507')
assert out2.count('445,132') == 2
assert out2.count('128,947') == 2 and out2.count('22,086') == 2 and out2.count('56,165') == 2
print('shortlink', 58188, '->', len(out2.encode()), 'para', len(NEWPARA.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(out)
SL.write_text(out2)
