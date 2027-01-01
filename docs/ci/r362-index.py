# R362 index: append round 360 row to both index pages.
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW_TAIL = "| 360 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-360.md`、`docs/rounds/publishing-channel.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 359 行（补记页表行二百零七 → 二百零八条、主索引份数句到「Round 36 到 Round 359，共三百二十五份」）；站点三页一笔：map 补第 359 行、到 145,458，两段表后句一起推到 359 与 358，now 四卡换 359–356、台账句到 `round-359.md` / 三百二十四份 / 二百一十条 / 十六万九千六百五十六字节 / 第 359 行、到 21,809，首页 `Latest` 补 R359 一段、到 65,925；四份描述型台账按现量口径收口到 471,126；末者建档 4,175，另推一页 `docs/rounds/publishing-channel.md` 2,391，又在对账页表体补 R360 一行。这一轮最要紧的一处不在内容上：两仓的 runner 将 `on: push: paths:` 写成了载荷路径（`docs/ci/r360-index.yml`、`ci/r360-site.yml`），而 runner 自己住在 `.github/workflows/` 下，两个路径永不匹配，推多少次都不触发自己，四笔数据全被压着；R361 将 `paths` 改回触发文件自身路径，同一机制七十五秒内即落地。教训一句：`paths` 写触发文件自身的路径，不是它要改的文件。 |"

ROW_MAIN = "| 360 | 2027-01-01 | [round-360.md](round-360.md) | 索引两页接上第 359 行：补记页 168,386 → 169,656、主索引 175,021 → 176,277、份数句到三百二十五份 | 站点三页一笔：map 144,296 → 145,458、now 21,809 → 21,809、index 65,134 → 65,925；四份台账 108,846 / 67,741 / 110,137 / 63,944；十六页合计 471,126（现量口径） | `f7a64c1` `6a3eaaf` `794aff6` `68ef9e1` `08fb9fc` `acf1b14` |"

OLD_COUNT = 'Round 36 到 Round 358，共三百二十四份'
NEW_COUNT = 'Round 36 到 Round 359，共三百二十五份'

# ---- tail page ----
T = TAIL.read_text()
b0 = len(T.encode())
L = T.split('\n')
assert L[218].startswith('| 359 |'), L[218][:20]
assert L[219] == '', repr(L[219][:20])
assert T.count('| 359 |') == 1, T.count('| 359 |')
L.insert(219, ROW_TAIL)
N = '\n'.join(L)
assert N.count(ROW_TAIL) == 1
assert N.count('| 360 |') == 1, N.count('| 360 |')
assert len(re.findall(r'^\| [0-9]', N, re.M)) == 209

# ---- main index ----
M = MAIN.read_text()
c0 = len(M.encode())
assert M.count(OLD_COUNT) == 1, M.count(OLD_COUNT)
assert M.count('| 359 |') == 1, M.count('| 359 |')
M2 = M.replace(OLD_COUNT, NEW_COUNT)
mm = M2.split('\n')
idx = [i for i, x in enumerate(mm) if x.startswith('| 359 |')]
assert len(idx) == 1, idx
mm.insert(idx[0] + 1, ROW_MAIN)
M3 = '\n'.join(mm)
assert M3.count('| 360 |') == 1, M3.count('| 360 |')
assert M3.count(NEW_COUNT) == 1, M3.count(NEW_COUNT)

TAIL.write_text(N)
MAIN.write_text(M3)
print('index-tail %d -> %d (+%d)' % (b0, len(N.encode()), len(N.encode()) - b0))
print('README     %d -> %d (+%d)' % (c0, len(M3.encode()), len(M3.encode()) - c0))
print('row_tail %d  row_main %d' % (len(ROW_TAIL.encode()), len(ROW_MAIN.encode())))
if os.environ.get('DRY'):
    sys.exit(0)
