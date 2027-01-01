import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
READ = ROOT / 'docs/rounds/README.md'

ROW = '| 340 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-340.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 339 行（补记页表行一百九十 → 一百九十一条、主索引份数句推到 Round 340 / 三百零四份）；站点三页一笔：map 补第 339 行、到 123,503，两段表后句一起推到 339 与 338，now 四卡换 339–336、台账句到 `round-339.md` / 三百零四份 / 一百九十条 / 145,099 字节 / 第 339 行、到 22,180，首页 `Latest` 补 R339 一段、到 52,960；四份描述型台账按现量口径收口到 436,577；末者建档，另在对账页表末补 R340 一行。这一轮三处计数断言都栽在「新段自己又引了一遍」上：`Round 339` 猜三真值二、`196,945` 猜一真值二、`150,547` 猜一真值二；另有一处，首页末句整行重写时丢掉了行首四个空格，整行少四字节。 |'

PARA = 'Round 340 六笔数据、两仓：索引两页接上第 339 行、到 145,099 与 151,737（`2190ec8`），份数句到三百零四份；站点三页一笔到 123,503 / 22,180 / 52,960（`e0cc435`），map 补第 339 行、两段表后句一起推到 339 与 338，now 四卡换 339–336；四份描述型台账按现量口径分两支收口到 436,577（`8d1e59d` / `1902287`），建档 3,631（`af8ce2d`），另在对账页表末补 R340 一行（`9cf63c9`）。另记：三处计数断言都栽在「新段自己又引了一遍」上——`Round 339` 猜三真值二、`196,945` 猜一真值二、`150,547` 猜一真值二；首页末句整行重写时丢了行首四空格，此后连缩进一起写。'

TROW = '| 340 | 2027-01-01 | [round-340.md](round-340.md) | 索引两页接上第 339 行：补记页 143,918 → 145,099、主索引 150,547 → 151,737、份数句到三百零四份 | 站点三页一笔：map 122,409 → 123,503、now 22,202 → 22,180、index 52,334 → 52,960；四份台账 76,720 / 55,845 / 98,401 / 52,145；十六页合计 436,577（现量口径） | `2190ec8` `e0cc435` `8d1e59d` `1902287` `af8ce2d` `9cf63c9` |'

s = TAIL.read_text()
assert len(s.encode()) == 145099, len(s.encode())
assert s.count('| 339 |') == 1, s.count('| 339 |')
L = s.split('\n')
assert len(L) == 228, len(L)
assert L[198].startswith('| 339 | 站点 '), L[198][:18]
assert len(L[198].encode()) == 1180, len(L[198].encode())
assert L[199] == ''
L.insert(199, ROW)
assert L[200] == ''
out = '\n'.join(L)
assert out.count('| 340 |') == 1
assert out.endswith('\n')
print('index-tail', len(s.encode()), '->', len(out.encode()), 'row', len(ROW.encode()))

r = READ.read_text()
assert len(r.encode()) == 151737, len(r.encode())
R = r.split('\n')
assert R[18].count('Round 36 到 Round 339，共三百零四份') == 1
assert R[18].endswith('页首那个是第一处。'), R[18][-30:]
assert R[325].startswith('| 339 | 2027-01-01'), R[325][:24]
assert len(R[325].encode()) == 429, len(R[325].encode())
assert R[326] == ''
R[18] = R[18].replace('Round 36 到 Round 339，共三百零四份', 'Round 36 到 Round 340，共三百零五份') + ' ' + PARA
R.insert(326, TROW)
assert R[327] == ''
outr = '\n'.join(R)
assert outr.count('| 340 |') == 1
assert outr.count('三百零五份') == 1, outr.count('三百零五份')
assert outr.count('Round 340') == 2, outr.count('Round 340')
assert outr.endswith('\n')
print('README', len(r.encode()), '->', len(outr.encode()), 'row', len(TROW.encode()), 'para', len(PARA.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(out)
READ.write_text(outr)
