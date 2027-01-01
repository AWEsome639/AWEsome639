import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

PA = '这一轮三处常数先现量再写：`map.html` 里以 `<tr><td>` 开头的行上一轮二百二十三、插一行后二百二十四；同一串当子串数是三百四十七与三百四十八。`now.html` 删掉 332 那张后 `round-332.md` 全页归零；`index.html` 末行改指之后 `round-335` 归零（它只在那末行里占 href 与链接文字两处），`round-336` 恰两处。'

PB = '这一轮三页一共长 1,649 字节：`map.html` 接上第 336 行（新行 899 字节、连换行 900，两段表后句各续 34），另将第 335 行里「四卡换 334–330」改回 334–331（全等长），到 120,283（长 968）；`now.html` 四张卡从 335–332 换到 336–333，新卡 597 字节、挤掉的 332 那行 572，台账句五处替换净长正九，相抵净长三十四字节，全页到 22,148；`index.html` 的 `Latest` 补 R336 一段并将末句改指 `round-336`，到 51,088（长 647）。三页 191,870 → 193,519，十六页 431,453。'

PC = '这一轮接的旧账在 `map.html` 第 335 行：那张行里写的是「四卡换 334–330」，而它那一轮 `now.html` 的四张卡是 334–331，这一轮改回；另记索引两页落地 141,701 与 148,320，与干跑一字不差。'

SP = ROOT / 'docs/publish-checks.md'
s = SP.read_text()
assert len(s.encode()) == 72952, len(s.encode())
assert s.endswith('与干跑一字不差。\n')
s2 = s.rstrip('\n') + '\n\n' + PA + '\n\n' + PB + '\n\n' + PC + '\n'
assert s2.count('431,453') == 1
print('publish-checks', len(s.encode()), '->', len(s2.encode()))

SL = ROOT / 'docs/shortlink-inventory.md'
t = SL.read_text()
assert len(t.encode()) == 53678, len(t.encode())
assert t.count('429,804') == 2 and t.count('428,122') == 2, (t.count('429,804'), t.count('428,122'))
T = t.split('\n')
assert T[2].startswith('时点：Round 336（2027-01-01）')
T[2] = T[2].replace('Round 336（2027-01-01）', 'Round 337（2027-01-01）').replace('页面合计 429,804 字节', '页面合计 431,453 字节')
for idx, va, vb in [(10, '| `map.html` | 119,315 |', '| `map.html` | 120,283 |'), (13, '| `now.html` | 22,114 |', '| `now.html` | 22,148 |'), (15, '| `index.html` | 50,441 |', '| `index.html` | 51,088 |')]:
    assert T[idx].startswith(va), T[idx][:40]
    T[idx] = T[idx].replace(va, vb)
out = '\n'.join(T)
SC = '\nRound 337 三页再长 1,649 字节：`map.html` 接上第 336 行（新行 899 字节、连换行 900，两段表后句各续 34 字节），并将第 335 行里「四卡换 334–330」改回 334–331（全等长），到 120,283（长 968）；`now.html` 四张卡从 335–332 换到 336–333，新卡 597 字节、挤掉的 332 那行 572，台账句五处替换净长正九字节，相抵净长三十四字节，全页到 22,148；`index.html` 的 `Latest` 补 R336 一段、末句改指 `round-336`，到 51,088（长 647）。三页 191,870 → 193,519，十六页合计 429,804 → 431,453。\n'
out = out.rstrip('\n') + '\n' + SC
assert out.count('429,804') == 2, out.count('429,804')
assert out.count('431,453') == 2
assert out.count('428,122') == 2
assert out.endswith('\n')
print('shortlink', len(t.encode()), '->', len(out.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

SP.write_text(s2)
SL.write_text(out)
