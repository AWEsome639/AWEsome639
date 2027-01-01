import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW = '| 337 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-337.md`、`docs/rounds/sums-audit.md` | 索两页接上第 336 行（补记页表行一百八十七 → 一百八十八条、主索引份数句推到 Round 337 / 三百零一份）；站点三页一笔：map 补第 336 行、到 120,283，两段表后句一起推到 336 与 335，now 四卡换 336–333、台账句到 `round-336.md` / 三百零一份 / 一百八十七条 / 141,701 字节 / 第 336 行、到 22,148，首页 `Latest` 补 R336 一段、到 51,088；四份描述型台账按现量口径收口到 431,453；末者建档，另在对账页表末补 R337 一行。这一轮将 map 第 335 行连着漂了三轮的范围改回来：那一行写着「四卡换 334–330」，而那一轮 now 实际是 334–331——「换数成篇」只换大号、小号原地不动，范围两头便一路偏着；新行里的范围此后手写，不进替换。 |'
ROW = ROW.replace('| 索两页', '| 索引两页', 1)

SEG = ' Round 337 六笔数据、两仓：索引两页接上第 336 行、到 141,701 与 148,320（`40e90c5`），份数句到三百零一份；站点三页一笔到 120,283 / 22,148 / 51,088（`6d45789`），map 补第 336 行、两段表后句一起推到 336 与 335，now 四卡换 336–333；四份描述型台账按现量口径分两支收口到 431,453（`098e8a7` / `1043d0f`），建档 3,679（`304d1ab`），另在对账页表末补 R337 一行（`f344b15`）。另记：map 第 335 行「四卡换 334–330」连着三轮将范围的两头漂着——换数成篇只换大号、小号原地不动，这一轮改回 334–331，新行里的范围此后手写、不进替换。'

TROW = '| 337 | 2027-01-01 | [round-337.md](round-337.md) | 索引两页接上第 336 行：补记页 140,520 → 141,701、主索引 147,213 → 148,320、份数句到三百零一份 | 站点三页一笔：map 119,315 → 120,283、now 22,114 → 22,148、index 50,441 → 51,088；四份台账 74,171 / 54,283 / 96,463 / 50,161；十六页合计 431,453（现量口径） | `40e90c5` `6d45789` `098e8a7` `1043d0f` `304d1ab` `f344b15` |'

t = TAIL.read_text()
assert len(t.encode()) == 141701, len(t.encode())
TL = t.split('\n')
k = [x for x, l in enumerate(TL) if l.startswith('| 336 | 站点 ')]
assert len(k) == 1, k
i = k[0]
assert TL[i + 1] == ''
assert TL[i].count('| 336 | 站点 ') == 1
TL.insert(i + 1, ROW)
tout = '\n'.join(TL)
assert tout.count('| 337 | 站点 ') == 1
assert len(tout.encode()) == 141701 + len(ROW.encode()) + 1, len(tout.encode())

m = MAIN.read_text()
assert len(m.encode()) == 148320, len(m.encode())
ML = m.split('\n')
assert ML[18].count('Round 36 到 Round 336，共三百零一份') == 1
ML[18] = ML[18].replace('Round 36 到 Round 336，共三百零一份', 'Round 36 到 Round 337，共三百零二份')
assert ML[18].endswith('先现量再写。')
ML[18] = ML[18] + SEG
r = [x for x, l in enumerate(ML) if l.startswith('| 336 | 2027-01-01 |')]
assert len(r) == 1, r
ML.insert(r[0] + 1, TROW)
mout = '\n'.join(ML)
assert mout.count('| 337 | 2027-01-01 |') == 1
assert mout.count('三百零二份') == 1

print('index-tail', len(t.encode()), '->', len(tout.encode()), 'row', len(ROW.encode()))
print('README', len(m.encode()), '->', len(mout.encode()), 'seg', len(SEG.encode()), 'trow', len(TROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(tout)
MAIN.write_text(mout)
