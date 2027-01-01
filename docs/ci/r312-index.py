import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P1 = ROOT / 'docs/rounds/index-tail.md'
P2 = ROOT / 'docs/rounds/README.md'

s1 = P1.read_text(encoding='utf-8')
L = s1.split('\n')
idx = [i for i, l in enumerate(L) if l.startswith('| 310 | 站点 ')]
assert len(idx) == 1, idx
i = idx[0]
assert L[i + 1] == '', repr(L[i + 1][:20])
ROW = '| 311 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-311.md` | 索引两页接上第 310 行（补记页表行一百六十 → 一百六十一条、主索引份数句推到 Round 310 / 二百七十五份），「维护口径」这一轮未添；站点三页一笔：map 补第 310 行、到 93,653、表后句改到 310 并注明这一行是 R311 补的，now 四卡换 307–310、台账句到 `round-310.md` / 一百六十一条 / 十万五千三百九十五字节 / 第 310 行、到 21,850，首页 `Latest` 补 R310 一段、到 35,652；四份描述型台账分两支收口到 389,089，顺手将阅读地图里一句陈旧的「表体止于第 294 行」改到真值；末者建档。这一轮逮住一处回执坑：站点载荷回执比本地少五字节，先 `diff` 认字才知是 `.__len__()` 与 `len([...])` 的写法之别；另记全角空格改由变量承载 | index-tail 104,052 → 105,395、主索引 116,716 → 117,816 · `5aaafae`；map 92,762 → 93,653、now 21,832 → 21,850、index 35,092 → 35,652 · `b3d89c8`；核对单 45,550 → 46,436、短链总账 36,923 → 37,425 · `2b8c890`；阅读地图 79,385 → 79,771、导航审计 30,031 → 30,619 · `00138aa`；round-311 新建 3,211 · `601b6ae` |'
L.insert(i + 1, ROW)
s1 = '\n'.join(L)
assert s1.count('| 311 | 站点 ') == 1

s2 = P2.read_text(encoding='utf-8')
old = 'Round 36 到 Round 310，共二百七十五份'
assert s2.count(old) == 1, s2.count(old)
s2 = s2.replace(old, 'Round 36 到 Round 311，共二百七十六份')
TAIL = '改写成转义写法再断言一次。'
assert s2.count(TAIL) == 1, s2.count(TAIL)
PARA = '再记 R311：站点载荷的回执比本机少五字节，先 `diff` 认字，才知是 `.__len__()` 与 `len([...])` 的写法之别，等价只是长短；全角空格改由一个变量承载（取码位 U+3000），三处文案里一次也没直接敲；`    </table>` 一页四处，不可作唯一锚，先按 `startswith` 定末行再断言下一行前十三字节。'
s2 = s2.replace(TAIL, TAIL + PARA)
L2 = s2.split('\n')
jj = [k for k, l in enumerate(L2) if l.startswith('| 310 | 2027-01-01')]
assert len(jj) == 1, jj
k = jj[0]
assert L2[k + 1] == '', repr(L2[k + 1][:20])
ROW2 = '| 311 | 2027-01-01 | [round-311.md](round-311.md) | 索引两页接上第 310 行：补记页 104,052 → 105,395、主索引 116,716 → 117,816、份数句到二百七十五份（`5aaafae`）；站点三页一笔，map 接上第 310 行、到 93,653，now 四卡换 307–310、到 21,850，首页补 R310 一段、到 35,652（`b3d89c8`），十六页合计 389,089；四份描述型台账分两支收口（`2b8c890` / `00138aa`），建档 3,211（`601b6ae`）；第六节轮次表补第 310 行。这一轮逮住一处回执坑：回执比本机少五字节，先 diff 认字才知是写法长短。 |'
L2.insert(k + 1, ROW2)
s2 = '\n'.join(L2)
assert s2.count('| 311 | 2027-01-01') == 1

if os.environ.get('DRY'):
    print('dry', len(s1.encode()), len(s2.encode()))
    sys.exit(0)

P1.write_text(s1, encoding='utf-8')
P2.write_text(s2, encoding='utf-8')
print('ok', len(s1.encode()), len(s2.encode()))
