import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = '| 336 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-336.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 335 行（补记页表行一百八十六 → 一百八十七条、主索引份数句推到 Round 336 / 三百零一份）；站点三页一笔：map 补第 335 行、到 119,315，两段表后句一起推到 335 与 334，now 四卡换 335–332、台账句到 `round-335.md` / 三百份 / 一百八十六条 / 140,520 字节 / 第 335 行、到 22,114，首页 `Latest` 补 R335 一段、到 50,441；四份描述型台账按现量口径收口到 429,804；末者建档，另在对账页表末补 R336 一行。这一轮的坑都在「按模板改数」上：新行与新卡是拿上一行逐处替换生成的，`（333 与 332）` 换完已是 `（334 与 332）`，照原字断言必零命中；一个档案名在一行里占 `href` 与链接文字两处；合计在四份台账里各出现一至四次，四处补丁只动断言、数据一笔没返工。 |'

SEG = ' Round 336 六笔数据、两仓：索引两页接上第 335 行、到 140,520 与 147,213（`a0040dc`），份数句到三百份；站点三页一笔到 119,315 / 22,114 / 50,441（`0f1a5b1`），map 补第 335 行、两段表后句一起推到 335 与 334，now 四卡换 335–332；四份描述型台账按现量口径分两支收口到 429,804（`9b7fa2a` / `bf51ee1`），建档 4,072（`f4d404b`），另在对账页表末补 R336 一行（`38a97ec`）。另记：按模板改数时，断言要写「替换后的样子」而不是模版里的原字；档案名在 `href` 与链接文字里各占一处；合计在四份台账里各出现一至四次，先现量再写。'

TROW = '| 336 | 2027-01-01 | [round-336.md](round-336.md) | 索引两页接上第 335 行：补记页 139,401 → 140,520、主索引 146,012 → 147,213、份数句到三百份 | 站点三页一笔：map 118,344 → 119,315、now 22,121 → 22,114、index 49,723 → 50,441；四份台账 72,952 / 53,678 / 95,754 / 49,361；十六页合计 429,804（现量口径） | `a0040dc` `0f1a5b1` `9b7fa2a` `bf51ee1` `f4d404b` `38a97ec` |'

TAIL = ROOT / 'docs/rounds/index-tail.md'
s = TAIL.read_text()
assert len(s.encode()) == 140520, len(s.encode())
L = s.split('\n')
idx = [k for k, l in enumerate(L) if l.startswith('| 335 | 站点 ')]
assert len(idx) == 1, idx
j = idx[0]
assert L[j + 1] == ''
L.insert(j + 1, ROW)
assert L[j + 2] == ''
out = '\n'.join(L)
assert out.count(ROW) == 1
assert out.count('| 336 |') == 1
print('index-tail', len(s.encode()), '->', len(out.encode()), 'row', len(ROW.encode()))

RM = ROOT / 'docs/rounds/README.md'
r = RM.read_text()
assert len(r.encode()) == 147213, len(r.encode())
R = r.split('\n')
assert R[18].count('Round 36 到 Round 335，共三百份') == 1
n336 = r.count('| 336 |')
NR = r.count('round-336.md')
R[18] = R[18].replace('Round 36 到 Round 335，共三百份', 'Round 36 到 Round 336，共三百零一份') + SEG
assert R[321].startswith('| 335 | 2027-01-01 | [round-335.md]'), R[321][:40]
R.insert(322, TROW)
out2 = '\n'.join(R)
assert out2.count('| 336 |') == n336 + 1, (n336, out2.count('| 336 |'))
assert out2.count('round-336.md') == NR + 2, (NR, out2.count('round-336.md'))
assert out2.endswith('\n')
print('README', len(r.encode()), '->', len(out2.encode()), 'row', len(TROW.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(out)
RM.write_text(out2)
