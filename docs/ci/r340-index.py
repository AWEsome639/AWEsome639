import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
READ = ROOT / 'docs/rounds/README.md'

ROW = '| 339 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-339.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 338 行（补记页表行一百八十九 → 一百九十条、主索引份数句推到 Round 339 / 三百零三份）；站点三页一笔：map 补第 338 行、到 122,409，两段表后句一起推到 338 与 337，now 四卡换 338–335、台账句到 `round-338.md` / 三百零三份 / 一百八十九条 / 143,918 字节 / 第 338 行、到 22,202，首页 `Latest` 补 R338 一段、到 52,334；四份描述型台账按现量口径收口到 434,879；末者建档，另在对账页表末补 R339 一行。这一轮三处教训：上一轮的尾句只能当线索，照抄下来的「此后」写成了「从此」、`endswith` 一验就红；别留「某份档案不在某页」这种断言——`map.html` 的轮次表本就逐行写着每一份档案名；删掉旧卡后重扫 `<ul class="now">` 要取第二处，页首那个列表是第一处。 |'

PARA = 'Round 339 六笔数据、两仓：索引两页接上第 338 行、到 143,918 与 150,547（`4212ede`），份数句到三百零三份；站点三页一笔到 122,409 / 22,202 / 52,334（`c168b22`），map 补第 338 行、两段表后句一起推到 338 与 337，now 四卡换 338–335；四份描述型台账按现量口径分两支收口到 434,879（`bd6f0b9` / `4623de0`），建档 3,501（`734c6c6`），另在对账页表末补 R339 一行（`a42384f`）。另记：上一轮的尾句只当线索，照抄来的「此后」写成「从此」、`endswith` 一验就红；别写「某档案不在某页」的断言，map 的轮次表本就逐行写着每一份档案名；删卡之后重扫 `now` 的列表要取第二处，页首那个是第一处。'

TROW = '| 339 | 2027-01-01 | [round-339.md](round-339.md) | 索引两页接上第 338 行：补记页 142,824 → 143,918、主索引 149,433 → 150,547、份数句到三百零三份 | 站点三页一笔：map 121,342 → 122,409、now 22,185 → 22,202、index 51,727 → 52,334；四份台账 75,863 / 55,309 / 97,759 / 51,459；十六页合计 434,879（现量口径） | `4212ede` `c168b22` `bd6f0b9` `4623de0` `734c6c6` `a42384f` |'

s = TAIL.read_text()
assert len(s.encode()) == 143918, len(s.encode())
assert s.count('| 338 |') == 1, s.count('| 338 |')
assert s.endswith('\n')
L = s.split('\n')
assert len(L) == 227, len(L)
assert L[197].startswith('| 338 | 站点 '), L[197][:20]
assert len(L[197].encode()) == 1093, len(L[197].encode())
assert L[198] == ''
L.insert(198, ROW)
assert L[199] == ''
out = '\n'.join(L)
assert out.count('| 339 |') == 1
assert out.endswith('\n')
print('index-tail', len(s.encode()), '->', len(out.encode()), 'row', len(ROW.encode()))

r = READ.read_text()
assert len(r.encode()) == 150547, len(r.encode())
R = r.split('\n')
assert R[18].count('Round 36 到 Round 338，共三百零三份') == 1
assert R[18].endswith('改回 `a0040dc`。'), R[18][-40:]
assert R[324].startswith('| 338 | 2027-01-01'), R[324][:24]
assert len(R[324].encode()) == 429, len(R[324].encode())
assert R[325] == ''
R[18] = R[18].replace('Round 36 到 Round 338，共三百零三份', 'Round 36 到 Round 339，共三百零四份') + ' ' + PARA
R.insert(325, TROW)
assert R[326] == ''
outr = '\n'.join(R)
assert outr.count('| 339 |') == 1
assert outr.count('三百零四份') == 1, outr.count('三百零四份')
assert outr.count('Round 339') >= 3
assert outr.endswith('\n')
print('README', len(r.encode()), '->', len(outr.encode()), 'row', len(TROW.encode()), 'para', len(PARA.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(out)
READ.write_text(outr)
