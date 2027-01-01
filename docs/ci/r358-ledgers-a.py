import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

PC_BLOCK = '\n\n'.join([
    '### Round 358',
    '站点三页先落地：`map.html` 142,092 → 143,163（第 357 行 1,002 字节、连换行 1,003，'
    '两段表后句各续 34 合 68），`now.html` 21,932 → 21,862（新卡 486，挤掉 353 那张 556，'
    '台账句 406 → 406），`index.html` 63,672 → 64,365（`Latest` 末续 R357 一段 693 字节、'
    '末行改指 `round-357`）。三页合计 227,696 → 229,390。',
    '索引两页随后：补记页 166,188 → 167,243（新行 1,054 字节，插在第 356 行之后、表后订正条之前），'
    '主索引 172,602 → 173,688（份数句「三百二十一份」改「三百二十二份」，同行末续 R358 段 650 字节，'
    '表体接上 `| 357 |` 行 435 字节）。',
    '这一轮三处断言都按现量回调：主索引里 `905f6b6` 真值是二（段里一处、表行一处）不是三；'
    '`三百二十份` 真值三（新段复述了旧句一处、表行一处、历史段一处）；`index.html` 里 `round-357` '
    '真值是一（只有末行那一处）。另：索引载荷推上去与本机 `cmp` 差两行——落库版本少了一个打印循环，'
    '行为等价，已用落库版本重跑 `DRY=1` 复核通过。',
    '结构数照旧现量：`map.html` 行数 615 → 616、行首 `<tr><td>` 244 → 245、子串 368 → 369，'
    '`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 357–354，`round-353` 归零；'
    '`index.html` 共 328 行，`round-355` 归零、`round-356` 住一枚。',
    '十六页合计按现量相加：465,630 → 467,324。',
])

SL_SEG = (
    'Round 358 三页再长 1,694 字节：`map.html` 接上第 357 行（新行 1,002 字节、连换行 1,003），'
    '两段表后句各续 34 合 68，到 143,163；`now.html` 四卡换 357–354（新卡 486 字节，'
    '挤掉的 353 那张 556，台账句由 406 到 406），净短 70，到 21,862；`index.html` 的 `Latest` '
    '末续 R357 一段 693 字节、末行改指 `round-357`，到 64,365。三页合计 227,696 → 229,390，'
    '十六页 465,630 → 467,324。图床短链这一轮无增减，仍二百六十七处、去重一百七十一个；'
    '页面里的外链皆为三十天签名票据，到期需替换。'
)

# --- publish-checks ---
p = PC.read_text()
b0 = len(p.encode())
assert b0 == 104162, b0
P = p.split('\n')
assert len(P) == 563
assert P[551] == '### Round 357', P[551]
assert p.endswith('465,630。\n'), repr(p[-12:])
assert PC_BLOCK.count('\n\n') == 5
pn = p.rstrip('\n') + '\n\n' + PC_BLOCK + '\n'
b1 = len(pn.encode())
print('publish-checks', b0, '->', b1, 'block', len(PC_BLOCK.encode()))
assert pn.count('### Round 358') == 1
assert pn.count('### Round 357') == 1
assert pn.count('467,324') == 1
assert pn.count('465,630') == 2
assert pn.count('229,390') == 1
assert pn.endswith('467,324。\n')

# --- shortlink-inventory ---
s = SL.read_text()
c0 = len(s.encode())
assert c0 == 65824, c0
M = s.split('\n')
assert len(M) == 240
assert M[2].startswith('时点：Round 357（2027-01-01）。')
assert '页面合计 465,630 字节' in M[2]
assert M[10] == '| `map.html` | 142,092 | 24 | 22 |', M[10]
assert M[13] == '| `now.html` | 21,932 | 26 | 24 |', M[13]
assert M[15] == '| `index.html` | 63,672 | 19 | 18 |', M[15]
M[2] = M[2].replace('时点：Round 357（2027-01-01）。', '时点：Round 358（2027-01-01）。', 1)
M[2] = M[2].replace('页面合计 465,630 字节', '页面合计 467,324 字节', 1)
M[10] = '| `map.html` | 143,163 | 24 | 22 |'
M[13] = '| `now.html` | 21,862 | 26 | 24 |'
M[15] = '| `index.html` | 64,365 | 19 | 18 |'
head = '\n'.join(M[:-2]).rstrip('\n')
sn = head + '\n\n' + SL_SEG + '\n\n'
c1 = len(sn.encode())
print('shortlink-inventory', c0, '->', c1, 'seg', len(SL_SEG.encode()))
assert sn.count('时点：Round 358') == 1
assert sn.count('467,324') == 2
assert sn.count('465,630') == 2
assert sn.count('143,163') == 2
assert sn.count('21,862') == 2
assert sn.count('64,365') == 2
assert sn.endswith('到期需替换。\n\n')
assert sn.split('\n')[-1] == '' and sn.split('\n')[-2] == ''

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(pn)
SL.write_text(sn)
