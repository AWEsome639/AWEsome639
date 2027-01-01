import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/publish-checks.md'
S = ROOT / 'docs/shortlink-inventory.md'

P1 = '这一轮三处常数全是现量：`map.html` 以 `<tr><td>` 开头的行 225 → 226、同一串当子串 349 → 350，两种写法分开断言；`index.html` 页共 328 行，末行 `round-337` 两处、改指之后归零，`round-338` 恰两处。'
P2 = '三页增量 1,067 + 17 + 607 = 1,691，十六页 433,188 → 434,879（`c168b22`）。`now.html` 只长 17 字节：新卡 569 减掉挤掉的 334 那行 552，台账句五处替换里只换字不改长短，相抵净长十七。'
P3 = '这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第十七轮。'
SEG = 'Round 339 三页再长 1,691 字节：`map.html` 接上第 338 行（新行 998 字节、连换行 999，两段表后句各续 34 字节），到 122,409（长 1,067）；`now.html` 四张卡从 337–334 换到 338–335，新卡 569 字节、挤掉的 334 那行 552，台账句五处替换只换字不改长短，相抵净长十七字节，全页到 22,202；`index.html` 的 `Latest` 补 R338 一段并将末句改指 `round-338`，到 52,334（长 607）。三页 195,254 → 196,945，十六页 434,879。'

s = P.read_text()
assert len(s.encode()) == 75068, len(s.encode())
assert s.endswith('另记索引两页落地 142,824 与 149,433，与干跑一字不差。\n'), repr(s[-60:])
outP = s.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n\n另记索引两页落地 143,918 与 150,547，与干跑一字不差。\n'
assert outP.count('434,879') == 1

q = S.read_text()
assert len(q.encode()) == 54796, len(q.encode())
L = q.split('\n')
assert L[2].startswith('时点：Round 338')
assert L[2].count('433,188') == 1
L[2] = L[2].replace('Round 338', 'Round 339', 1).replace('433,188', '434,879', 1)
assert L[2].startswith('时点：Round 339')
for old, new in (('| `map.html` | 121,342 |', '| `map.html` | 122,409 |'), ('| `now.html` | 22,185 |', '| `now.html` | 22,202 |'), ('| `index.html` | 51,727 |', '| `index.html` | 52,334 |')):
    hit = [k for k, l in enumerate(L) if l.startswith(old)]
    assert len(hit) == 1, (old, hit)
    L[hit[0]] = L[hit[0]].replace(old, new, 1)
outS = '\n'.join(L).rstrip('\n') + '\n\n' + SEG + '\n'
assert outS.count('433,188') == q.count('433,188') - 1, (outS.count('433,188'), q.count('433,188'))
assert outS.count('434,879') == 2, outS.count('434,879')
assert outS.count('195,254') == q.count('195,254')
assert 'Round 339' in outS

print('publish-checks', len(s.encode()), '->', len(outP.encode()))
print('shortlink', len(q.encode()), '->', len(outS.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(outP)
S.write_text(outS)
