import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SL = ROOT / 'docs/shortlink-inventory.md'
PC = ROOT / 'docs/publish-checks.md'

OLD_POINT = '时点：Round 315（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 394,434 字节。'
NEW_POINT = '时点：Round 316（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 395,680 字节。'

BULLET = 'R316：`map.html` §06 补第 315 行、表后句改到 315 并注「第 315 行是 Round 316 补的」，到 98,121（长 875）；`now.html` 四卡换 312–315、台账句到 `round-315.md` / 二百八十份 / 一百六十六条 / 十一万二千六百零五字节 / 第 315 行，到 21,908（短 27：新卡 503、挤掉的 311 那行 524，相减 21 字节，台账句里「二百七十九→二百八十」少三字节、「一千一百二十七→二千六百零五」少三字节）；`index.html` 的 `Latest` 补 R315 一段、末句改指 `round-315`，到 37,717（长 398）。三页合计 394,434 → 395,680（+1,246）。短链仍二百六十七处，这一轮一张未增。'

PARA_1 = '**同一个档案名在一页里出现两处，计数别预设一。** now 载荷写着 `assert new_n.count(' + chr(39) + 'round-315.md' + chr(39) + ') == 1`，可卡片与台账句都要写这份档案名，真值二。R306 那轮在同一处栽过一次，隔了十轮又犯；现在写 `== 2`，并在行尾注明「卡片与台账句各一处」。'
PARA_2 = '**段内提轮次写短号，页面计数先现量。** 首页载荷 `assert new_c.count(' + chr(39) + 'round-315' + chr(39) + ') == 3` 也预设错了：新段里只写 `R315`，整页 `round-315` 恰两处（href 与锚文字）。改前先用 `grep -o` 加 `wc -l` 现量，别从「段里提了一句」推出第三处。'

s = SL.read_text(encoding='utf-8')
assert s.count(OLD_POINT) == 1, s.count(OLD_POINT)
s2 = s.replace(OLD_POINT, NEW_POINT)
for old, new in [
    ('| `map.html` | 97,246 | 24 | 22 |', '| `map.html` | 98,121 | 24 | 22 |'),
    ('| `now.html` | 21,935 | 26 | 24 |', '| `now.html` | 21,908 | 26 | 24 |'),
    ('| `index.html` | 37,319 | 19 | 18 |', '| `index.html` | 37,717 | 19 | 18 |'),
]:
    assert s2.count(old) == 1, old
    s2 = s2.replace(old, new)
assert s2.endswith('\n')
s2 = s2.rstrip('\n') + '\n\n' + BULLET + '\n'
assert s2.count('395,680') == 2, s2.count('395,680')
assert s2.count('394,434') == 2, s2.count('394,434')

p = PC.read_text(encoding='utf-8')
assert p.count(PARA_1) == 0
tail = '数与数对不上时，先将两边摊开认字，比猜快。'
assert p.count(tail) == 1
assert p.endswith('\n')
p2 = p.rstrip('\n') + '\n\n' + PARA_1 + '\n\n' + PARA_2 + '\n'
assert p2.count('round-315.md') == 1

print('shortlink', len(s.encode()), '->', len(s2.encode()))
print('publish', len(p.encode()), '->', len(p2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

SL.write_text(s2, encoding='utf-8')
PC.write_text(p2, encoding='utf-8')
print('written')
