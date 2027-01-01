import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

p1 = ROOT / 'docs/publish-checks.md'
p2 = ROOT / 'docs/shortlink-inventory.md'

p = p1.read_text(encoding='utf-8')
s = p2.read_text(encoding='utf-8')

PARA = (
    '\n\n'
    '**缩进别照着眼睛抄，`lstrip()` 认字。** Round 317 的站点载荷头一版写 '
    '`assert IL[126].startswith(' + chr(39) + '     <b>Latest:</b> ' + chr(39) + ')`，'
    '五个空格，而首页那一行实际是四个；改成 `lstrip().startswith(...)` 才过。'
    '眉批的缩进在编辑器里看不出宽窄，断言要么先 `lstrip()`，要么先拿前导空格现量一遍，'
    '别凭屏幕上那点空白下结论。\n\n'
    '**同一行要替换前的计数，先将整行摊开数。** 首页末行「分轮记录见第 315 轮 … `round-315`」'
    '看着像两处 `315`，实际三处：正文里的「第 315 轮」、href 里的 `round-315.md`、锚文字 `round-315`。'
    '头一版写 `count(' + chr(39) + '315' + chr(39) + ') == 2` 直接跑红；'
    '改成先量 `n315`，再断言替换后 `count(' + chr(39) + '316' + chr(39) + ') == n316 + n315`，判据才跟得住。'
    '这一条与上一条其实是同一件事的两副面孔：行内的几处，眼睛多数不准。'
)
assert '缩进别照着眼睛抄' not in p
assert p.endswith('推出第三处。\n')
new_p = p + PARA

OLD_T = '时点：Round 316（2027-01-01）'
NEW_T = '时点：Round 317（2027-01-01）'
OLD_SUM = '页面合计 395,680 字节'
NEW_SUM = '页面合计 396,898 字节'
assert s.count(OLD_T) == 1
assert s.count(OLD_SUM) == 1

rows = [
    ('| `map.html` | 98,121 | 24 | 22 |', '| `map.html` | 98,998 | 24 | 22 |'),
    ('| `now.html` | 21,908 | 26 | 24 |', '| `now.html` | 21,866 | 26 | 24 |'),
    ('| `index.html` | 37,717 | 19 | 18 |', '| `index.html` | 38,100 | 19 | 18 |'),
]
for a, b in rows:
    assert s.count(a) == 1, a
    s = s.replace(a, b)

s = s.replace(OLD_T, NEW_T).replace(OLD_SUM, NEW_SUM)
assert s.count(OLD_T) == 0
assert s.count(OLD_SUM) == 0
assert s.count('时点：Round 317（2027-01-01）') == 1
assert s.count('页面合计 396,898 字节') == 1

BULLET = (
    '- Round 317 换数到 R317：`map.html` 接上第 316 行、表后句改到第 316 行并注明这一行是 R317 补的、'
    '到 98,998（长 877 字节）；`now.html` 的四张卡从 311–314 换到 312–315，'
    '新卡 473 字节、挤掉的 312 那行 512，两下相减短 39 字节，'
    '台账句里「二百八十→二百八十一」多三字节、「一百六十六→一百六十七」只换一个字、字节不动，'
    '「十一万二千六百零五→十一万四千零一」少六字节，三处相抵净短 3 字节，全页短 42 字节；'
    '`index.html` 的 `Latest` 补 R316 一段、末句改指 `round-316`、到 38,100（长 383）。'
    '三页合计 395,680 → 396,898（+1,218）。短链仍二百六十七处，这一轮一张未增。'
)
assert 'Round 317 换数到 R317' not in s
new_s = s.rstrip('\n') + '\n' + BULLET + '\n'
assert new_s.count('Round 317 换数到 R317') == 1
assert new_s.count('396,898') == s.count('396,898') + 1

if os.environ.get('DRY'):
    print('publish-checks', len(p.encode()), '->', len(new_p.encode()))
    print('shortlink-inventory', len(s.encode()), '->', len(new_s.encode()))
    sys.exit(0)

p1.write_text(new_p, encoding='utf-8')
p2.write_text(new_s, encoding='utf-8')
print('publish-checks', len(new_p.encode()))
print('shortlink-inventory', len(new_s.encode()))
