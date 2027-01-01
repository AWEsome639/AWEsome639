import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CHK = ROOT / 'docs/publish-checks.md'
INV = ROOT / 'docs/shortlink-inventory.md'

P1 = (
    '**载荷的根目录按层数数，别凭记。** Round 314 的索引载荷头一版写 '
    '`for _ in range(3): ROOT = ROOT.parent`，可 `__file__` 的 `.parent` 已经算过一次，'
    '于是 ROOT 指到了克隆的上一层，`read_text` 直接报 '
    '`FileNotFoundError: /tmp/r314/docs/rounds/index-tail.md`。改成 '
    '`Path(__file__).resolve().parent.parent.parent`，将层数一次写清，比循环数着数稳。'
)
P2 = (
    '**断言也会写错，每条都要对得上真值。** 同一份载荷里还留了一句 '
    '`assert new_t.count(\'| 313 |\') == 2`，可新插的那一行只有一处 `| 313 |`，写成 2 就是给自己埋雷；'
    '好在上一条先红了，没走到这里。断言不是越多越好，每一条都得能落回到解量得到的数上。'
)

BUL = (
    '- Round 314 换数到 R314：`map.html` 接上第 313 行、表后句改到第 313 行并注明这一行是 R314 补的、'
    '到 96,368（长 907 字节）；`now.html` 的四张卡从 309–312 换到 310–313，新卡 512 字节、'
    '挤掉的 309 那行 503，两下相减长 9 字节；`index.html` 的 `Latest` 补 R313 一段、'
    '末句改指 `round-313`、到 36,903（长 404）。三页合计 391,789 → 393,109（+1,320）。'
    '短链仍二百六十七处，这一轮一张未增。'
)

old_c = CHK.read_text(encoding='utf-8')
assert old_c.endswith('\n')
assert old_c.count('插卡是 insert，不是赋值。') == 1
assert old_c.count('Round 314') == 0
new_c = old_c.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n'
assert new_c.count('载荷的根目录按层数数，别凭记。') == 1
assert new_c.count('断言也会写错，每条都要对得上真值。') == 1

old_v = INV.read_text(encoding='utf-8')
assert old_v.endswith('\n')
assert old_v.count('时点：Round 313（2027-01-01）') == 1
v1 = old_v.replace('时点：Round 313（2027-01-01）', '时点：Round 314（2027-01-01）')
assert v1.count('页面合计 391,789 字节。') == 1
v2 = v1.replace('页面合计 391,789 字节。', '页面合计 393,109 字节。')
for a, b in (('| `map.html` | 95,461 | 24 | 22 |', '| `map.html` | 96,368 | 24 | 22 |'),
               ('| `now.html` | 21,895 | 26 | 24 |', '| `now.html` | 21,904 | 26 | 24 |'),
               ('| `index.html` | 36,499 | 19 | 18 |', '| `index.html` | 36,903 | 19 | 18 |')):
    assert v2.count(a) == 1, a
    v2 = v2.replace(a, b)
assert v2.count('| `map.html` | 96,368 | 24 | 22 |') == 1
assert v2.count('| `now.html` | 21,904 | 26 | 24 |') == 1
assert v2.count('| `index.html` | 36,903 | 19 | 18 |') == 1
assert v2.count('- Round 314 换数到 R314：') == 0
new_v = v2.rstrip('\n') + '\n' + BUL + '\n'
assert new_v.count('- Round 314 换数到 R314：') == 1
assert new_v.count('393,109') == 2, new_v.count('393,109')

print('checks', len(old_c.encode()), '->', len(new_c.encode()))
print('inventory', len(old_v.encode()), '->', len(new_v.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

CHK.write_text(new_c, encoding='utf-8')
INV.write_text(new_v, encoding='utf-8')
print('written')
