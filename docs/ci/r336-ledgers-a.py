import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

PA = '这一轮三处常数先现量再写：`map.html` 里以 `<tr><td>` 开头的行上一轮二百一十三、插一行后二百一十三加一即二百一十三；不好，误写——真的两个数是二百一十二与二百一十三，同一串当子串数是三百四十六与三百四十七。'

PB = '这一轮三页一共长 1,682 字节：`map.html` 接上第 335 行（新行 902 字节、连换行 903，两段表后句各续 34），到 119,315（长 971）；`now.html` 四张卡从 334–331 换到 335–332，新卡 570 字节、挤掉的 331 那行 565，台账句五处替换净长负十二，相抵净短七字节，全页到 22,114；`index.html` 的 `Latest` 补 R335 一段并将末句改指 `round-335`，到 50,441（长 718）。三页 190,188 → 191,870，十六页 429,804。'

PC = '这一轮两处坑都在「改数成篇」上：`map.html` 的新行与 `now.html` 的新卡都是拿上一行、上一张逐处替换生成的，而 `（333 与 332）` 这串在 333 换 334 之后已经变成了 `（334 与 332）`，仍照原字去断言必零命中，得按替换后的样子写；另记索引两页落地 140,520 与 147,213，与干跑一字不差。'

SP = ROOT / 'docs/publish-checks.md'
s = SP.read_text()
assert len(s.encode()) == 71881, len(s.encode())
assert s.endswith('正是末行里 `href` 与链接文字各一处。\n') is False
assert s.endswith('\n')
s2 = s.rstrip('\n') + '\n\n' + PA + '\n\n' + PB + '\n\n' + PC + '\n'
assert s2.count('429,804') == 2
print('publish-checks', len(s.encode()), '->', len(s2.encode()))

SL = ROOT / 'docs/shortlink-inventory.md'
t = SL.read_text()
assert len(t.encode()) == 53155, len(t.encode())
assert t.count('428,122') == 2 and t.count('426,473') == 2, (t.count('428,122'), t.count('426,473'))
T = t.split('\n')
assert T[2].startswith('时点：Round 335（2027-01-01）')
T[2] = T[2].replace('Round 335（2027-01-01）', 'Round 336（2027-01-01）').replace('页面合计 428,122 字节', '页面合计 429,804 字节')
for idx, va, vb in [(10, '| `map.html` | 118,344 |', '| `map.html` | 119,315 |'), (13, '| `now.html` | 22,121 |', '| `now.html` | 22,114 |'), (15, '| `index.html` | 49,723 |', '| `index.html` | 50,441 |')]:
    assert T[idx].startswith(va), T[idx][:40]
    T[idx] = T[idx].replace(va, vb)
out = '\n'.join(T)
SC = '\nRound 336 三页再长 1,682 字节：`map.html` 接上第 335 行（新行 902 字节、连换行 903，两段表后句各续 34 字节），到 119,315（长 971）；`now.html` 四张卡从 334–331 换到 335–332，新卡 570 字节、挤掉的 331 那行 565，台账句五处替换净长负十二字节，相抵净短七字节，全页到 22,114；`index.html` 的 `Latest` 补 R335 一段、末句改指 `round-335`，到 50,441（长 718）。三页 190,188 → 191,870，十六页合计 428,122 → 429,804。\n'
out = out.rstrip('\n') + '\n' + SC
assert out.count('428,122') == 2, out.count('428,122')
assert out.count('426,473') == 2
assert out.endswith('\n')
print('shortlink', len(t.encode()), '->', len(out.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

SP.write_text(s2)
SL.write_text(out)
