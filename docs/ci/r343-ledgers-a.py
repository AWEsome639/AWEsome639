import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

P1 = ('三页再长 1,815 字节：`map.html` 接上第 342 行（新行 1,029 字节、连换行 1,030，'
      '两段表后句各续一句并推到 342 与 341，合 68），到 126,759（长 1,098）；'
      '`now.html` 四张卡从 341–338 换到 342–339，新卡 555 字节、挤掉的 338 那行 569，'
      '台账句五处替换里前四处同名同长、第五处「十四万七千二百八十」与「十四万八千四百零九」'
      '同为九个汉字、字节不变，相抵净短十四字节，全页到 22,125；`index.html` 的 `Latest` '
      '补 R342 一段并把末句改指 `round-342`，到 54,907（长 731）。三页 201,976 → 203,791，'
      '十六页 441,725。')
P2 = ('这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；'
      '段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第二十一轮。')
P3 = '另记索引两页落地 148,409 与 155,099，与干跑一字不差。'
P4 = ('这一轮的坑有三个。头一个最浅：载荷正文头一版先落了一串占位串、只有十一字节的空壳，'
      '随即补了一笔正文（`952c388`），此后落笔前先看一眼本地字节。'
      '第二个是字面全角空格：本机写的是真字符、推上去的版里写成 `\\u3000`，'
      '在单引号串里 Python 照样解释成全角空格，干跑数一处不差，而落盘文件比本机短三十七字节；'
      '于是把推送版取回、在干净克隆上重跑一遍干跑，数与本地那版完全一样才挂 runner。'
      '第三个是旧名归零：`index.html` 末行改指之后 `round-341` 全页真值零，头版按「还剩两处」写必红。')
P5 = ('这一轮两处常数仍是现量：`map.html` 行数 600 → 601，以 `<tr><td>` 开头的行 229 → 230、'
      '同一串当子串 353 → 354。')
NEWP = '\n\n'.join([P1, P2, P3, P4, P5])

s = PC.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 79006, len(s.encode())
assert s.rstrip('\n').endswith('352 → 353。'), s[-60:]
out = s.rstrip('\n') + '\n\n' + NEWP + '\n'
assert out.count('441,725') == 1
assert out.count('203,791') == 1, out.count('203,791')
assert out.count('126,759') == 1
assert out.count('148,409') == 1
print('publish-checks', 79006, '->', len(out.encode()))

t = SL.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 56944, len(t.encode())
assert t.count('439,910') == 2
assert t.count('438,296') == 1
t = t.replace('时点：Round 342（2027-01-01）', '时点：Round 343（2027-01-01）')
assert t.count('时点：Round 343') == 1
t = t.replace('页面合计 439,910 字节', '页面合计 441,725 字节')
assert t.count('441,725') == 1
TL = t.split('\n')
assert TL[10] == '| `map.html` | 125,661 | 24 | 22 |', repr(TL[10])
assert TL[13] == '| `now.html` | 22,139 | 26 | 24 |', repr(TL[13])
assert TL[15] == '| `index.html` | 54,176 | 19 | 18 |', repr(TL[15])
TL[10] = '| `map.html` | 126,759 | 24 | 22 |'
TL[13] = '| `now.html` | 22,125 | 26 | 24 |'
TL[15] = '| `index.html` | 54,907 | 19 | 18 |'
t = '\n'.join(TL)
TL2 = t.split('\n')
assert TL2[10] == '| `map.html` | 126,759 | 24 | 22 |'
S1 = ('Round 343 三页再长 1,815 字节：`map.html` 接上第 342 行（新行 1,029 字节、连换行 1,030，'
      '两段表后句各续一句并推到 342 与 341，合 68），到 126,759（长 1,098）；'
      '`now.html` 四张卡从 341–338 换到 342–339，新卡 555 字节、挤掉的 338 那行 569，'
      '台账句五处替换字节相抵为零，全页到 22,125（净短 14）；'
      '`index.html` 的 `Latest` 补 R342 一段并把末句改指 `round-342`，到 54,907（长 731）。'
      '三页 201,976 → 203,791，十六页 441,725。外链皆为三十天签名票据，到期需替换。')
t = t.rstrip('\n') + '\n\n' + S1 + '\n'
assert t.count('441,725') == 2, t.count('441,725')
assert t.count('Round 343') == 2, t.count('Round 343')
assert t.endswith('\n')
print('shortlink-inventory', 56944, '->', len(t.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(out)
SL.write_text(t)
