import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

ROW_TAIL = '| 312 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-312.md` | 索引两页接上第 311 行（补记页表行一百六十二 → 一百六十三条、主索引份数句推到 Round 311 / 二百七十六份），「维护口径」这一轮未添；站点三页一笔：map 补第 311 行、到 94,548、表后句改到 311 并注明这一行是 R312 补的，now 四卡换 308–311、台账句到 `round-311.md` / 一百六十二条 / 十万六千八百三十六字节 / 第 311 行、到 21,889，首页 `Latest` 补 R311 一段、到 36,161；四份描述型台账分两支收口到 390,532；末者建档。这一轮换了推法：载荷先推、再拉回克隆干跑，长文案只敲一遍，三支回执与本机全等；另记字节账要两头量，now 那三十九字节是新卡减掉被挤掉的那行 | index-tail 105,395 → 106,836、主索引 117,816 → 118,797 · `0ac16f2`；map 93,653 → 94,548、now 21,850 → 21,889、index 35,652 → 36,161 · `7368bac`；核对单 46,436 → 47,286、短链总账 37,425 → 37,903 · `51d3390`；阅读地图 79,771 → 80,077、导航审计 30,619 → 31,142 · `b4686b6`；round-312 新建 2,872 · `a8f2045` |'

ROW_IDX = '| 312 | 2027-01-01 | [round-312.md](round-312.md) | 索引两页接上第 311 行：补记页 105,395 → 106,836、主索引 117,816 → 118,797、份数句到二百七十六份（`0ac16f2`）；站点三页一笔，map 接上第 311 行、到 94,548，now 四卡换 308–311、到 21,889，首页补 R311 一段、到 36,161（`7368bac`），十六页合计 390,532；四份描述型台账分两支收口（`51d3390` / `b4686b6`），建档 2,872（`a8f2045`）；第六节轮次表补第 311 行。这一轮换了推法：载荷先推、再拉回克隆干跑，长文案只敲一遍，三支回执与本机全等。'

ADD = ' 再记 R312：载荷改成先推到 `docs/ci/`、再 `git fetch` 之后 `git checkout FETCH_HEAD -- <载荷>` 落回克隆干跑，长文案只敲一遍，三支回执与本机 `wc -c` 全等（4,529 / 2,723 / 3,623）；另记字节账要两头量，`now.html` 那三十九字节正是新卡 524 减掉被挤掉的 485。'

L = TAIL.read_text(encoding='utf-8').split('\n')
hit = [i for i, l in enumerate(L) if l.startswith('| 311 | 站点 ')]
assert len(hit) == 1, len(hit)
i = hit[0]
assert L[i + 1] == '', repr(L[i + 1])[:40]
L.insert(i + 1, ROW_TAIL)
tail_new = '\n'.join(L)

M = IDX.read_text(encoding='utf-8').split('\n')
old = 'Round 36 到 Round 311，共二百七十六份'
assert M[18].count(old) == 1, M[18].count(old)
M[18] = M[18].replace(old, 'Round 36 到 Round 312，共二百七十七份')
assert M[18].count('再记 R312') == 0
M[18] = M[18] + ADD
hit2 = [i for i, l in enumerate(M) if l.startswith('| 311 | 2027-01-01 |')]
assert len(hit2) == 1, len(hit2)
M.insert(hit2[0] + 1, ROW_IDX)
idx_new = '\n'.join(M)

if os.environ.get('DRY'):
    print('dry', len(tail_new.encode()), len(idx_new.encode()))
    sys.exit(0)

TAIL.write_text(tail_new, encoding='utf-8')
IDX.write_text(idx_new, encoding='utf-8')
print('ok', len(tail_new.encode()), len(idx_new.encode()))
