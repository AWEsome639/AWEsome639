import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SI = ROOT / 'docs/shortlink-inventory.md'

PC_PARAS = [
    '这一轮三页共长 1,532 字节。`map.html` 接上第 355 行（新行 1,002 字节、连换行 1,003），到 141,041；'
    '两段表后句各续一句并推到 355 与 354，各 34 字节、合 68。`now.html` 四张卡换 355–352'
    '（新卡 485 字节，挤掉的 351 那张 563），台账句五处换字，到 400 字节，净短 84，到 21,980。'
    '`index.html` 的 `Latest` 段末续 R355 一段 545 字节，末行两处改指 `round-355`，到 63,101。'
    '1,003 加 68 是 1,071，减 84、加 545，三笔相加正是 1,532。',

    '索引两页先落地：补记页 163,981 → 165,068（新行 1,086 字节，插在第 354 行之后、表后订正条之前），'
    '主索引 170,472 → 171,505（份数句到「Round 36 到 Round 355，共三百二十份」，同行末续 R355 段 601 字节，'
    '表体接上 `| 355 |` 行 434 字节）。两页共长 1,033 以外的部分，由份数句的四字替换抵掉。',

    '这一轮的坑只一处半。短链总账里 `460,894` 与 `462,524` 改前各住两枚（一在上一轮末段、一在本轮新段），'
    '先按一枚写、再按三枚改都红，第三回现量才定数。另半处在索引载荷：主索引的新内容里 `462,524` 恰好住三枚'
    '（段里两次、表行一次），按两枚写也红。',

    '结构数照旧现量：`map.html` 行数 613 → 614、行首 `<tr><td>` 242 → 243、子串 366 → 367，'
    '`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 355–352，`round-351` 归零；'
    '`index.html` 共 328 行，`round-354` 归零、`round-355` 住两枚。',

    '十六页合计按现量相加：462,524 → 464,056。',
]

SI_TAIL = (
    'Round 356 三页再长 1,532 字节：`map.html` 接上第 355 行（新行 1,002 字节、连换行 1,003），'
    '两段表后句各续 34 合 68，到 141,041；`now.html` 四卡换 355–352（新卡 485 字节，挤掉的 351 那张 563，'
    '台账句由 406 到 400），净短 84，到 21,980；`index.html` 的 `Latest` 末续 R355 一段 545 字节、'
    '末行改指 `round-355`，到 63,101。三页合计 224,590 → 226,122，十六页 462,524 → 464,056。'
    '图床短链这一轮无增减，仍二百六十七处、去重一百七十一个；页面里的外链皆为三十天签名票据，到期需替换。'
)

# --- publish-checks ---
s = PC.read_text()
b0 = len(s.encode())
assert b0 == 101095, b0
assert s.endswith('十六页合计按现量相加：460,894 → 462,524。\n')
assert s.count('### Round 356') == 0
block = '### Round 356\n\n' + '\n\n'.join(PC_PARAS) + '\n'
t = s.rstrip('\n') + '\n\n' + block
b1 = len(t.encode())
print('publish-checks', b0, '->', b1, 'block', len(block.encode()))
assert t.endswith('十六页合计按现量相加：462,524 → 464,056。\n')
assert t.count('### Round 356') == 1
assert t.count('464,056') == 1
assert t.count('462,524') == 4, t.count('462,524')

# --- shortlink-inventory ---
u = SI.read_text()
c0 = len(u.encode())
assert c0 == 64604, c0
M = u.split('\n')
assert M[2].startswith('时点：Round 355（2027-01-01）')
assert M[2].count('462,524') == 1
assert M[10].startswith('| `map.html` | 139,970 |')
assert M[13].startswith('| `now.html` | 22,064 |')
assert M[15].startswith('| `index.html` | 62,556 |')
M[2] = M[2].replace('Round 355', 'Round 356', 1).replace('462,524', '464,056', 1)
M[10] = M[10].replace('139,970', '141,041', 1)
M[13] = M[13].replace('22,064', '21,980', 1)
M[15] = M[15].replace('62,556', '63,101', 1)
body = '\n'.join(M[:-2]).rstrip('\n')
v = body + '\n\n' + SI_TAIL + '\n\n'
c1 = len(v.encode())
print('shortlink', c0, '->', c1, 'tail', len(SI_TAIL.encode()))
assert v.endswith('到期需替换。\n\n')
assert v.count('464,056') == 2
assert v.count('462,524') == 2
assert v.count('141,041') == 2 and v.count('21,980') == 2 and v.count('63,101') == 2
assert v.count('Round 356') == 2

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(t)
SI.write_text(v)
