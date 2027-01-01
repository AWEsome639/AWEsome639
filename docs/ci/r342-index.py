import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW = '| 341 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-341.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 340 行（补记页表行一百九十一 → 一百九十二条、主索引份数句推到 Round 341 / 三百零五份）；站点三页一笔：map 补第 340 行、到 124,594，两段表后句一起推到 340 与 339，now 四卡换 340–337、台账句到 `round-340.md` / 三百零五份 / 一百九十一条 / 146,186 字节 / 第 340 行、到 22,185，首页 `Latest` 补 R340 一段、到 53,583；四份描述型台账按现量口径收口到 438,296；末者建档 3,630，另在对账页表末补 R341 一行。这一轮两处断言栽在「一句话同时住在两段里」上：map 表后那句上一轮已续过一句、本轮再续必成两枚，`22,185` 与 `198,643` 也各被老段落占着一枚；另将上一轮丢掉的首页末行四空格补回。 |'

MAINROW = '| 341 | 2027-01-01 | [round-341.md](round-341.md) | 索引两页接上第 340 行：补记页 145,099 → 146,186、主索引 151,737 → 152,877、份数句到三百零五份 | 站点三页一笔：map 123,503 → 124,594、now 22,180 → 22,185、index 52,960 → 53,583；四份台账 77,571 / 56,408 / 99,100 / 52,865；十六页合计 438,296（现量口径） | `97274d7` `e56fc3f` `657998f` `23d193e` `17d5be1` `813da5e` |'

NOTE = ' Round 341 六笔数据、两仓：索引两页接上第 340 行、到 146,186 与 152,877（`97274d7`），份数句到三百零五份；站点三页一笔到 124,594 / 22,185 / 53,583（`e56fc3f`），map 补第 340 行、两段表后句一起推到 340 与 339，now 四卡换 340–337；四份描述型台账按现量口径分两支收口到 438,296（`657998f` / `23d193e`），建档 3,630（`17d5be1`），另在对账页表末补 R341 一行（`813da5e`）。另记：`map.html` 表后那句上一轮已续过一句，本轮再续一句，`count` 真值二；`22,185` 与 `198,643` 也各被老段落占着一枚，落笔前先现量。'

t = TAIL.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 146186, len(t.encode())
L = t.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| 340 | 站点 ')]
assert len(i) == 1, i
j = i[0]
assert L[j + 1] == '', repr(L[j + 1])[:80]
assert L[j + 2].startswith('> 订正'), repr(L[j + 2])[:40]
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| 341 |') == 1
assert len(out.encode()) == 146186 + len(ROW.encode()) + 1, len(out.encode())
print('index-tail', 146186, '->', len(out.encode()), 'row', len(ROW.encode()))

m = MAIN.read_text()
assert m.endswith('\n')
assert len(m.encode()) == 152877, len(m.encode())
N = m.split('\n')
assert N[18].count('Round 36 到 Round 340，共三百零五份') == 1
assert N[18].endswith('此后连缩进一起写。'), N[18][-40:]
N[18] = N[18].replace('Round 36 到 Round 340，共三百零五份', 'Round 36 到 Round 341，共三百零六份') + NOTE
assert N[325].startswith('| 339 | ') and N[326].startswith('| 340 | ')
assert N[327] == ''
N.insert(327, MAINROW)
out2 = '\n'.join(N)
assert out2.count('| 341 |') == 1
assert out2.count('三百零六份') == 1
assert out2.count('97274d7') == 2, out2.count('97274d7')
print('rounds/README', 152877, '->', len(out2.encode()), 'row', len(MAINROW.encode()), 'note', len(NOTE.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(out)
MAIN.write_text(out2)
