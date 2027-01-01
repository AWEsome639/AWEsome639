import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = '| 335 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-335.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 334 行（补记页表行一百八十五 → 一百八十六条、主索引份数句推到 Round 335 / 三百份）；站点三页一笔：map 补第 334 行、到 118,344，两段表后句一起推到 334 与 333，now 四卡换 334–331、台账句到 `round-334.md` / 一百八十五条 / 十三万九千四百零一字节 / 第 334 行、到 22,121，首页 `Latest` 补 R334 一段、到 49,723；四份描述型台账按现量口径收口到 428,122；末者建档，另在对账页表末补 R335 一行。这一轮将上一轮写错的那一行改对了：map 第 333 行的台账句，上一轮写成一百八十四条 / 138,218，而它那一轮 now 的台账句是一百八十三 / 137,050，写新行时一并改回；`<tr><td>` 的行首数与子串数这回分开写，一次就过。 |'

SEG = ' Round 335 六笔数据、两仓：索引两页接上第 334 行、到 139,401 与 146,012（`d097095`），份数句到三百份；站点三页一笔到 118,344 / 22,121 / 49,723（`8d90b1f`），map 补第 334 行、两段表后句一起推到 334 与 333，now 四卡换 334–331；四份描述型台账按现量口径分两支收口到 428,122（`cc9c9cc` / `6dce5dd`），建档 3,666（`323b580`），另在对账页表末补 R335 一行（`a352e89`）。另记：写新行前先回上一轮建档，对一眼它自己的台账句——map 第 333 行的份数与字节，上一轮写成了一百八十四条 / 138,218，而那一轮 now 的台账句其实是一百八十三 / 137,050，这一轮一并改回；`<tr><td>` 的行首数与子串数这回分开写，一次就过。'

TROW = '| 335 | 2027-01-01 | [round-335.md](round-335.md) | 索引两页接上第 334 行：补记页 138,218 → 139,401、主索引 144,878 → 146,012、份数句到三百份 | 站点三页一笔：map 117,367 → 118,344、now 22,160 → 22,121、index 49,012 → 49,723；四份台账 71,881 / 53,155 / 95,115 / 48,673；十六页合计 428,122（现量口径） | `d097095` `8d90b1f` `cc9c9cc` `6dce5dd` `323b580` `a352e89` |'

TAIL = ROOT / 'docs/rounds/index-tail.md'
s = TAIL.read_text()
assert len(s.encode()) == 139401, len(s.encode())
L = s.split('\n')
idx = [k for k, l in enumerate(L) if l.startswith('| 334 | 站点 ')]
assert len(idx) == 1, idx
j = idx[0]
assert L[j + 1] == ''
assert len(L[j].encode()) == 1182
L.insert(j + 1, ROW)
assert L[j + 2] == ''
out = '\n'.join(L)
assert out.count(ROW) == 1
assert out.count('| 335 |') == 1
print('index-tail', len(s.encode()), '->', len(out.encode()), 'row', len(ROW.encode()))

RM = ROOT / 'docs/rounds/README.md'
r = RM.read_text()
assert len(r.encode()) == 146012, len(r.encode())
R = r.split('\n')
assert R[18].count('Round 36 到 Round 334，共二百九十九份') == 1
n335 = r.count('| 335 |')
nr335 = r.count('round-335.md')
R[18] = R[18].replace('Round 36 到 Round 334，共二百九十九份', 'Round 36 到 Round 335，共三百份') + SEG
assert R[320].startswith('| 334 | 2027-01-01 | [round-334.md]'), R[320][:40]
assert len(R[320].encode()) == 432
R.insert(321, TROW)
out2 = '\n'.join(R)
assert out2.count('| 335 |') == n335 + 1, (n335, out2.count('| 335 |'), '| 335 |')
assert out2.count('round-335.md') == nr335 + 1, (nr335, out2.count('round-335.md'))
assert out2.endswith('\n')
print('README', len(r.encode()), '->', len(out2.encode()), 'row', len(TROW.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(out)
RM.write_text(out2)
