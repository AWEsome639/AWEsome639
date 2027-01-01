import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

P = [
 'Round 344 三页再长 1,782 字节：`map.html` 接上第 343 行（新行 1,040 字节、连换行 1,041，两段表后句各续一句并推到 343 与 342，各 34 字节、合 68），到 127,868（长 1,109）；`now.html` 四张卡从 342–339 换到 343–340，新卡 563 字节、挤掉的 339 那行 554，台账句五处替换里前四处同名同长、第五处「十四万八千四百零九」换「十四万九千六百四十一」多一个汉字，相抵净长十二字节，全页到 22,137；`index.html` 的 `Latest` 补 R343 一段（661 字节）并将末句改指 `round-343`，到 55,568（长 661）。',
 '这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第二十二轮。',
 '另记索引两页落地 149,641 与 156,379，与干跑一字不差。',
 '这一轮的坑有四处。一是补记页那行比上一轮长了两百字节（1,231 对 1,029），因为描述里多写了两处坑，照上一轮的行宽估数必错，得现量。二是 `map.html` 两段表后句各以「第 342 行是 Round 343 补的，落点与一句话都取自」收尾，两段各住一枚，须用「落点」作尾锚才分得开，改完各验一枚。三是 `now.html` 台账句这回不再是零字节：换的那个数多了一个汉字，页面净长十二里有三字节出自它。四是断言里的常数又有两处：「三百零八份」与「441,725」在主索引各住两枚（份数句与新段），猜一会红。',
 '这一轮两处常数仍是现量：`map.html` 行数 601 → 602，以 `<tr><td>` 开头的行 230 → 231、同一串当子串 354 → 355。',
]

NEWPARA = ('Round 344 三页再长 1,782 字节：`map.html` 接上第 343 行（新行 1,040 字节、连换行 1,041，'
           '两段表后句各续一句并推到 343 与 342，合 68），到 127,868（长 1,109）；'
           '`now.html` 四张卡从 342–339 换到 343–340，新卡 563 字节、挤掉的 339 那行 554，'
           '台账句里「十四万八千四百零九」换「十四万九千六百四十一」多一个汉字（+3），'
           '相抵净长十二字节，全页到 22,137；'
           '`index.html` 的 `Latest` 补 R343 一段并把末句改指 `round-343`，到 55,568（长 661）。'
           '三页 203,791 → 205,573，十六页 443,507。外链皆为三十天签名票据，到期需替换。')

s = PC.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 80783, len(s.encode())
assert s.rstrip('\n').endswith('以 `<tr><td>` 开头的行 229 → 230、同一串当子串 353 → 354。')
assert s.count('443,507') == 0
assert s.count('602') == 0
out = s.rstrip('\n') + '\n\n' + '\n\n'.join(P) + '\n'
assert out.endswith('。\n')
assert out.count('443,507') == 0
assert out.count('602') == 1, out.count('602')
print('publish-checks', 80783, '->', len(out.encode()), 'paras', len(P))

t = SL.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 57526, len(t.encode())
L = t.split('\n')
assert L[2].startswith('时点：Round 343（2027-01-01）。')
assert L[2].count('441,725 字节') == 1
L[2] = L[2].replace('时点：Round 343（2027-01-01）。', '时点：Round 344（2027-01-01）。')
L[2] = L[2].replace('441,725 字节', '443,507 字节')
assert L[10] == '| `map.html` | 126,759 | 24 | 22 |'
assert L[13] == '| `now.html` | 22,125 | 26 | 24 |'
assert L[15] == '| `index.html` | 54,907 | 19 | 18 |'
L[10] = '| `map.html` | 127,868 | 24 | 22 |'
L[13] = '| `now.html` | 22,137 | 26 | 24 |'
L[15] = '| `index.html` | 55,568 | 19 | 18 |'
out2 = '\n'.join(L).rstrip('\n') + '\n\n' + NEWPARA + '\n'
assert out2.endswith('外链皆为三十天签名票据，到期需替换。\n')
assert out2.count('441,725') == 1
assert out2.count('443,507') == 2, out2.count('443,507')
assert out2.count('127,868') == 2 and out2.count('22,137') == 2 and out2.count('55,568') == 2
print('shortlink', 57526, '->', len(out2.encode()), 'para', len(NEWPARA.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(out)
SL.write_text(out2)
