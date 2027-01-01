import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- 1. publish-checks.md ----------
PC = ROOT / 'docs/publish-checks.md'
P1 = ('这一轮三页共长 1,792 字节：`map.html` 接上第 349 行（新行 1,043 字节、连换行 1,044，'
      '两段表后句各续一句并推到 349 与 348，合 70），到 134,485（长 1,112）；'
      '`now.html` 四张卡从 348–345 换到 349–346，新卡 548 字节、挤掉的 345 那行 542，'
      '台账句里「二百条」替「一百九十九条」少三个汉字、净短 9，全页到 22,069（短 3）；'
      '`index.html` 的 `Latest` 补 R349 一段 683 字节并将末句改指 `round-349`，到 59,655（长 683）。')
P2 = ('这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；'
      '段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第二十八轮。')
P3 = '另记索引两页落地 157,659 与 163,704，与干跑一字不差。'
P4 = ('这一轮的坑有四处。一是补记页那行这回长了六十一字节（1,379 对 1,318），描述里补了四处数，行宽仍只能现量。'
      '二是主索引里「三百一十三份」改完仍住五枚——份数句换到「三百一十四份」后余两枚，'
      '再挂上本轮段里的两枚与表行里的一枚正好五枚，按四枚写断言会红。'
      '三是 `map.html` 两段表后句的尾句在本轮重叠一处：「第 348 行是 Round 349 补的」改前住一枚、'
      '两段各续一句后住两枚，按一枚写必红。'
      '四是 `now.html` 的「三百一十四份」只住台账句一处，卡片里写的是三百一十三份，按两枚写也会红。')
P5 = ('这一轮两处常数仍是现量：`map.html` 行数 607 → 608，以 `<tr><td>` 开头的行 236 → 237、'
      '同一串当子串 360 → 361。')

c = PC.read_text()
assert c.endswith('\n')
assert len(c.encode()) == 91116, len(c.encode())
assert c.count('452,351') == 0 and c.count('450,533') == 1
assert c.count('这一轮的坑有四处') == 6
c1 = c.rstrip('\n') + '\n\n' + '\n\n'.join((P1, P2, P3, P4, P5)) + '\n'
assert c1.count('这一轮的坑有四处') == 7
assert c1.count('452,351') == 0
print('publish-checks', 91116, '->', len(c1.encode()), 'paras', [len(x.encode()) for x in (P1, P2, P3, P4, P5)])

# ---------- 2. shortlink-inventory.md ----------
PS = ROOT / 'docs/shortlink-inventory.md'
S6 = ('Round 350 三页再长 1,792 字节：`map.html` 接上第 349 行（新行 1,043 字节、连换行 1,044，'
      '两段表后句各续一句并推到 349 与 348，合 70），到 134,485（长 1,112）；'
      '`now.html` 四张卡从 348–345 换到 349–346，新卡 548 字节、挤掉的 345 那行 542，'
      '台账句里「二百条」替「一百九十九条」少三个汉字、净短 9，全页到 22,069（短 3）；'
      '`index.html` 的 `Latest` 补 R349 一段 683 字节并将末句改指 `round-349`，到 59,655（长 683）。'
      '三页 214,417 → 216,209，十六页 454,143。外链皆为三十天签名票据，到期需替换。')

q = PS.read_text()
assert q.endswith('\n')
assert len(q.encode()) == 61314, len(q.encode())
assert q.count('452,351') == 2
assert q.count('454,143') == 0
QL = q.split('\n')
assert QL[2].startswith('时点：Round 349（2027-01-01）')
assert '页面合计 452,351 字节' in QL[2]
QL[2] = QL[2].replace('时点：Round 349（2027-01-01）', '时点：Round 350（2027-01-01）', 1).replace(
    '页面合计 452,351 字节', '页面合计 454,143 字节', 1)
assert QL[10] == '| `map.html` | 133,373 | 24 | 22 |'
assert QL[13] == '| `now.html` | 22,072 | 26 | 24 |'
assert QL[15] == '| `index.html` | 58,972 | 19 | 18 |'
QL[10] = '| `map.html` | 134,485 | 24 | 22 |'
QL[13] = '| `now.html` | 22,069 | 26 | 24 |'
QL[15] = '| `index.html` | 59,655 | 19 | 18 |'
assert QL[-2].startswith('Round 349 三页再长 1,818 字节')
assert QL[-1] == ''
QL.insert(len(QL) - 1, S6)
QL.insert(len(QL) - 1, '')
q1 = '\n'.join(QL)
assert q1.endswith('\n')
assert q1.count('452,351') == 1
assert q1.count('454,143') == 2
assert q1.count('134,485') == 2 and q1.count('22,069') == 2 and q1.count('59,655') == 2
print('shortlink', 61314, '->', len(q1.encode()), 'para', len(S6.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(c1)
PS.write_text(q1)
