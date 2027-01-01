import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
T = ROOT / 'docs/rounds/index-tail.md'
R = ROOT / 'docs/rounds/README.md'

ROW_T = '| 338 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-338.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 337 行（补记页表行一百八十八 → 一百八十九条、主索引份数句推到 Round 338 / 三百零二份）；站点三页一笔：map 补第 337 行、到 121,342，两段表后句一起推到 337 与 336，now 四卡换 337–334、台账句到 `round-337.md` / 三百零二份 / 一百八十八条 / 142,824 字节 / 第 337 行、到 22,185，首页 `Latest` 补 R337 一段、到 51,727；四份描述型台账按现量口径收口到 433,188；末者建档，另在对账页表末补 R338 一行。这一轮两处教训：断言「全页只有一枚」之前先把旧值数一遍——那枚 431,453 上一轮的段里本就有一个；换数成篇的段落里短号最容易漏换，`docs/reading-map.md` 第 373 行那处 `d097095` 改回 `a0040dc`。 |'

SEG = ' Round 338 六笔数据、两仓：索引两页接上第 337 行、到 142,824 与 149,433（`51ca814`），份数句到三百零二份；站点三页一笔到 121,342 / 22,185 / 51,727（`67e1a14`），map 补第 337 行、两段表后句一起推到 337 与 336，now 四卡换 337–334；四份描述型台账按现量口径分两支收口到 433,188（`df986e8` / `426a7b8`），建档 3,705（`4c09034`），另在对账页表末补 R338 一行（`99c6460`）。另记：断言「全页只一枚」先解量，上一轮段里那枚 431,453 差点被当脏数；换数成篇的段落里短号最容易漏换，`docs/reading-map.md` 第 373 行那处 `d097095` 改回 `a0040dc`。'

ROW_R = '| 338 | 2027-01-01 | [round-338.md](round-338.md) | 索引两页接上第 337 行：补记页 141,701 → 142,824、主索引 148,320 → 149,433、份数句到三百零二份 | 站点三页一笔：map 120,283 → 121,342、now 22,148 → 22,185、index 51,088 → 51,727；四份台账 75,068 / 54,796 / 97,111 / 50,742；十六页合计 433,188（现量口径） | `51ca814` `67e1a14` `df986e8` `426a7b8` `4c09034` `99c6460` |'

s = T.read_text()
assert len(s.encode()) == 142824, len(s.encode())
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| 337 | 站点 ')]
assert len(i) == 1, i
j = i[0]
assert L[j + 1] == '', repr(L[j + 1][:40])
L.insert(j + 1, ROW_T)
outT = '\n'.join(L)
assert outT.endswith('\n')
assert outT.count('| 338 | 站点 ') == 1

r = R.read_text()
assert len(r.encode()) == 149433, len(r.encode())
M = r.split('\n')
m = [k for k, l in enumerate(M) if l.startswith('Round 36 到 Round 337，共三百零二份')]
assert len(m) == 1, m
q = m[0]
assert M[q].endswith('新行里的范围从此手写、不进替换。'), repr(M[q][-40:])
M[q] = M[q].replace('Round 36 到 Round 337', 'Round 36 到 Round 338', 1).replace('共三百零二份', '共三百零三份', 1) + SEG
n = [k for k, l in enumerate(M) if l.startswith('| 337 | 2027-01-01 |')]
assert len(n) == 1, n
p = n[0]
assert M[p + 1] == '', repr(M[p + 1][:40])
M.insert(p + 1, ROW_R)
outR = '\n'.join(M)
assert outR.count('| 338 | 2027-01-01 |') == 1
assert outR.count('round-338.md') == 2, outR.count('round-338.md')
assert outR.endswith('\n')

print('index-tail', len(s.encode()), '->', len(outT.encode()), 'row', len(ROW_T.encode()))
print('README', len(r.encode()), '->', len(outR.encode()), 'seg', len(SEG.encode()), 'row', len(ROW_R.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

T.write_text(outT)
R.write_text(outR)
