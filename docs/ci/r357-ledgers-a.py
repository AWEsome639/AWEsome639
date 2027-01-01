import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SI = ROOT / 'docs/shortlink-inventory.md'

PC_PARAS = [
    '这一轮三页共长 1,574 字节。`map.html` 接上第 356 行（新行 982 字节、连换行 983），到 142,092；'
    '两段表后句各续一句并推到 356 与 355，各 34 字节、合 68。`now.html` 四张卡换 356–353'
    '（新卡 482 字节，挤掉的 352 那张 536），台账句五处换字，到 406 字节，净短 48，到 21,932。'
    '`index.html` 的 `Latest` 段末续 R356 一段 571 字节，末行两处改指 `round-356`，到 63,672。'
    '983 加 68 是 1,051，减 48、加 571，三笔相加正是 1,574。',

    '索引两页先落地：补记页 165,068 → 166,188（新行 1,119 字节，插在第 355 行之后、表后订正条之前），'
    '主索引 171,505 → 172,602（份数句「三百二十份」改「三百二十一份」，同行末续 R356 段 662 字节，'
    '表体接上 `| 356 |` 行 431 字节）。',

    '这一轮两处红，都是枚数。索引载荷里断言「新段写完后 `三百二十份` 归零」，真值是一——新段自己又提了一次；'
    '主索引里 `49506a2` 真值是三（段里两处、表行一处），按两枚写会红。',

    '结构数照旧现量：`map.html` 行数 614 → 615、行首 `<tr><td>` 243 → 244、子串 367 → 368，'
    '`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 356–353，`round-352` 归零；'
    '`index.html` 共 328 行，`round-355` 归零、`round-356` 住两枚。',

    '十六页合计按现量相加：464,056 → 465,630。',
]

SI_TAIL = (
    'Round 357 三页再长 1,574 字节：`map.html` 接上第 356 行（新行 982 字节、连换行 983），'
    '两段表后句各续 34 合 68，到 142,092；`now.html` 四卡换 356–353（新卡 482 字节，挤掉的 352 那张 536，'
    '台账句由 400 到 406），净短 48，到 21,932；`index.html` 的 `Latest` 末续 R356 一段 571 字节、'
    '末行改指 `round-356`，到 63,672。三页合计 226,122 → 227,696，十六页 464,056 → 465,630。'
    '图床短链这一轮无增减，仍二百六十七处、去重一百七十一个；页面里的外链皆为三十天签名票据，到期需替换。'
)

# --- publish-checks ---
s = PC.read_text()
b0 = len(s.encode())
assert b0 == 102718, b0
assert s.endswith('十六页合计按现量相加：462,524 → 464,056。\n')
assert s.count('### Round 357') == 0
block = '### Round 357\n\n' + '\n\n'.join(PC_PARAS) + '\n'
t = s.rstrip('\n') + '\n\n' + block
b1 = len(t.encode())
print('publish-checks', b0, '->', b1, 'block', len(block.encode()))
assert t.endswith('十六页合计按现量相加：464,056 → 465,630。\n')
assert t.count('### Round 357') == 1
assert t.count('465,630') == 1
assert t.count('464,056') == 2, t.count('464,056')
assert t.count('227,696') == 0

# --- shortlink-inventory ---
u = SI.read_text()
c0 = len(u.encode())
assert c0 == 65216, c0
M = u.split('\n')
assert M[2].startswith('时点：Round 356（2027-01-01）')
assert M[2].count('464,056') == 1
assert M[10].startswith('| `map.html` | 141,041 |')
assert M[13].startswith('| `now.html` | 21,980 |')
assert M[15].startswith('| `index.html` | 63,101 |')
M[2] = M[2].replace('Round 356', 'Round 357', 1).replace('464,056', '465,630', 1)
M[10] = M[10].replace('141,041', '142,092', 1)
M[13] = M[13].replace('21,980', '21,932', 1)
M[15] = M[15].replace('63,101', '63,672', 1)
body = '\n'.join(M[:-2]).rstrip('\n')
v = body + '\n\n' + SI_TAIL + '\n\n'
c1 = len(v.encode())
print('shortlink', c0, '->', c1, 'tail', len(SI_TAIL.encode()))
assert v.endswith('到期需替换。\n\n')
assert v.count('465,630') == 2
assert v.count('142,092') == 2 and v.count('21,932') == 2 and v.count('63,672') == 2
assert v.count('Round 357') == 2

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(t)
SI.write_text(v)
