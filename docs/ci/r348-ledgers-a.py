import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CHK = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

P1 = ('这一轮三页共长 1,816 字节：`map.html` 接上第 347 行（新行 1,046 字节、连换行 1,047，两段表后句各续一句并推到 347 与 346，合 68），'
      '到 132,265（长 1,115）；`now.html` 四张卡从 346–343 换到 347–344，新卡 551 字节、挤掉的 343 那行 563，台账句五处换字相抵为零，净短 12，全页到 22,054；'
      '`index.html` 的 `Latest` 补 R347 一段并把末句改指 `round-347`，到 58,280（长 713）。三页 210,783 → 212,599，十六页 450,533。')
P2 = ('这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；段内那两句「第 N 行是 Round M 补的」只往串尾续，'
      '两段差一轮的缺口照旧挂着，连着第二十六轮。')
P3 = '另记索引两页落地 154,960 与 161,217，与干跑一字不差。'
P4 = ('这一轮的坑有四处。一是补记页那行与上一轮等长（1,357 对 1,357），描述里换的是等长字句，行宽仍只能现量。'
      '二是 `map.html` 两段表后句的尾锚仍落在同一句「落点与一句话都取自」上，两段各住一枚，按行号分开改、改完在两段里各验一枚新句；'
      '改完两段的字节会相等，拿「改后必须不同」去断言第二段必红——这一轮就红了一次。'
      '三是 `now.html` 台账句五处换字后仍是 406 对 406，页面净短 12 全由换卡出（551 对 563），只看台账句会以为页面没动。'
      '四是卡片扫描的范围若按「列表起址加两百行」写，越过文件尾会抛 IndexError，范围该取到文件长度。')
P5 = ('这一轮两处常数仍是现量：`map.html` 行数 605 → 606，以 `<tr><td>` 开头的行 234 → 235、同一串当子串 358 → 359。')

SL_TAIL = ('Round 348 三页再长 1,816 字节：`map.html` 接上第 347 行（新行 1,046 字节、连换行 1,047，两段表后句各续一句并推到 347 与 346，合 68），'
           '到 132,265（长 1,115）；`now.html` 四张卡从 346–343 换到 347–344，新卡 551 字节、挤掉的 343 那行 563，台账句五处换字相抵为零，净短 12，全页到 22,054；'
           '`index.html` 的 `Latest` 补 R347 一段并把末句改指 `round-347`，到 58,280（长 713）。三页 210,783 → 212,599，十六页 450,533。'
           '外链皆为三十天签名票据，到期需替换。')

# ---- publish-checks.md ----
s = CHK.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 87743, len(s.encode())
assert s.count('450,533') == 0
base = s.rstrip('\n')
out = base + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n\n' + P4 + '\n\n' + P5 + '\n'
assert out.count('450,533') == 1
assert out.endswith('358 → 359。\n')
assert out.count('这一轮的坑有四处') == s.count('这一轮的坑有四处') + 1
print('publish-checks', 87743, '->', len(out.encode()),
      'p', [len(x.encode()) for x in (P1, P2, P3, P4, P5)])

# ---- shortlink-inventory.md ----
t = SL.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 60080, len(t.encode())
assert t.count('时点：Round 347（2027-01-01）') == 1
assert t.count('| `map.html` | 131,150 | 24 | 22 |') == 1
assert t.count('| `now.html` | 22,066 | 26 | 24 |') == 1
assert t.count('| `index.html` | 57,567 | 19 | 18 |') == 1
assert t.count('448,717') == 2, t.count('448,717')
t = t.replace('时点：Round 347（2027-01-01）', '时点：Round 348（2027-01-01）')
t = t.replace('页面合计 448,717 字节', '页面合计 450,533 字节')
t = t.replace('| `map.html` | 131,150 | 24 | 22 |', '| `map.html` | 132,265 | 24 | 22 |')
t = t.replace('| `now.html` | 22,066 | 26 | 24 |', '| `now.html` | 22,054 | 26 | 24 |')
t = t.replace('| `index.html` | 57,567 | 19 | 18 |', '| `index.html` | 58,280 | 19 | 18 |')
assert t.count('页面合计 450,533 字节') == 1
assert t.count('448,717') == 1
L = t.split('\n')
assert L[-1] == ''
tail = [k for k, l in enumerate(L) if l.startswith('Round 347 三页再长 1,816 字节：')]
assert len(tail) == 1, tail
j = tail[0]
assert j == len(L) - 2, (j, len(L))
assert L[j].endswith('外链皆为三十天签名票据，到期需替换。')
to = t.rstrip('\n') + '\n\n' + SL_TAIL + '\n'
assert to.endswith('到期需替换。\n')
assert to.count('450,533') == 2, to.count('450,533')
assert to.count('Round 348 三页再长') == 1
assert to.count('446,901') == 1
print('shortlink', 60080, '->', len(to.encode()), 'tail', len(SL_TAIL.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

CHK.write_text(out)
SL.write_text(to)
