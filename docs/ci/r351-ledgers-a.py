import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

P1 = ('这一轮三页共长 1,877 字节：`map.html` 接上第 350 行（新行 1,072 字节、连换行 1,073，'
      '两段表后句各续一句并推到 350 与 349，合 68），到 135,626（长 1,141）；'
      '`now.html` 四张卡从 349–346 换到 350–347，新卡 565 字节、挤掉的 346 那行 542，'
      '台账句里「三百一十五份」替「三百一十四份」多一个汉字、「二百零一条」替「二百条」多一个汉字、'
      '补记页字节换成「十五万九千零三」，净短 3，全页到 22,089（长 20）；'
      '`index.html` 的 `Latest` 补 R350 一段 716 字节并将末句改指 `round-350`，到 60,371（长 716）。')

P2 = ('这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；'
      '段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第二十九轮。')

P3 = '另记索引两页落地 159,003 与 165,087，与干跑一字不差。'

P4 = ('这一轮的坑有四处。一是份数句换到「三百一十五份」后，主索引里「三百一十三份」仍住五枚、'
      '「三百一十四份」住三枚——新段与新表行各添一枚、份数句原处被替掉，两种写法各按各的数断言才不红。'
      '二是 `map.html` 两段表后句这回同句不同轮：第一段落尾接「第 350 行是 Round 351 补的」、'
      '第二段落尾接「第 349 行是 Round 350 补的」，两段各续 34 字节、合 68，'
      '拿「两段改后字节相等」或「不等」都不可靠。三是 `now.html` 挤掉 346 那张后仍要按 href 全扫一遍确认顺序，'
      '`round-346.md` 在页里只住一处、`round-350.md` 住两处（卡片与台账句）。'
      '四是十六页合计从 454,143 走到 456,020 是逐页现量相加，'
      '短链总账的合计在第二行与 §六 末段各住一枚，计数按二写。')

P5 = ('这一轮两处常数仍是现量：`map.html` 行数 608 → 609，'
      '以 `<tr><td>` 开头的行 237 → 238、同一串当子串 361 → 362。')

S6 = ('Round 351 三页再长 1,877 字节：`map.html` 接上第 350 行（新行 1,072 字节、连换行 1,073，'
      '两段表后句各续一句并推到 350 与 349，合 68），到 135,626；`now.html` 四张卡换 350–347、'
      '新卡 565 挤掉 346 那行的 542，台账句净短 3，到 22,089；`index.html` 的 `Latest` 补 R350 一段 716 字节，'
      '到 60,371。十六页合计 454,143 → 456,020。图床短链没有新增也没有失效，'
      '全站仍是二百六十七处、逐页相加二百三十二、去重一百七十一，'
      '既有外链皆为三十天签名票据，到期需替换。')

s = PC.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 92771, len(s.encode())
L = s.split('\n')
assert L[-1] == ''
assert s.count('这一轮的坑有四处') == 7
assert s.count('450,533') == 1
assert s.count('452,351') == 0
assert s.count('454,143') == 0
assert L[-2].startswith('这一轮两处常数仍是现量：`map.html` 行数 607 → 608')
body = s.rstrip('\n')
pc_out = body + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n\n' + P4 + '\n\n' + P5 + '\n'
assert pc_out.count('这一轮的坑有四处') == 8
assert pc_out.count('454,143') == 1
assert pc_out.count('456,020') == 1

t = SL.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 61944, len(t.encode())
T = t.split('\n')
assert T[2].count('Round 350（2027-01-01）') == 1
assert T[2].count('454,143') == 1
assert T[10].startswith('| `map.html` | 134,485 |')
assert T[13].startswith('| `now.html` | 22,069 |')
assert T[15].startswith('| `index.html` | 59,655 |')
assert t.count('454,143') == 2
assert t.count('452,351') == 1
T[2] = T[2].replace('Round 350（2027-01-01）', 'Round 351（2027-01-01）').replace('454,143', '456,020')
T[10] = T[10].replace('134,485', '135,626')
T[13] = T[13].replace('22,069', '22,089')
T[15] = T[15].replace('59,655', '60,371')
sl_out = '\n'.join(T).rstrip('\n') + '\n\n' + S6 + '\n\n'
assert sl_out.count('456,020') == 2
assert sl_out.count('452,351') == 1

print('publish-checks', 92771, '->', len(pc_out.encode()), [len(x.encode()) for x in (P1, P2, P3, P4, P5)])
print('shortlink', 61944, '->', len(sl_out.encode()), 'tail', len(S6.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(pc_out)
SL.write_text(sl_out)
