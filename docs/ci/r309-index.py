import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


ROW_TAIL = '| 308 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-308.md` | 索引两页接上第 307 行（补记页表行一百五十七 → 一百五十八条、主索引份数句推到 Round 307 / 二百七十二份），「维护口径」这一轮未添；站点三页一笔：map 补第 307 行、到 90,877、表后句改到 307 并注明这一行是 R308 补的，now 四卡换 304–307、台账句到 `round-307.md` / 一百五十八条 / 十万一千三百四十一字节 / 第 307 行、到 21,807，首页 `Latest` 补 R307 一段、到 34,038；四份描述型台账分两支收口到 384,656；末者建档。这一轮干跑里逮住一处顺序坑：首页末句同一行里两处都含同一个档案名，先换前一处、后一处的锚串就没了、计数归零，改法是将两段合成一整串一次换 | index-tail 100,053 → 101,341、主索引 113,573 → 114,610 · `14dd4be`；map 89,968 → 90,877、now 21,798 → 21,807、index 33,484 → 34,038 · `1339f48`；核对单 42,924 → 43,815、短链总账 35,115 → 35,826 · `2cff7ce`；阅读地图 76,499 → 77,430、导航审计 28,267 → 28,884 · `691ecdf`；round-308 新建 3,042 · `a097feb` |'

p1 = 'docs/rounds/index-tail.md'
s1 = read(p1)
L1 = s1.split('\n')
hit = [i for i, l in enumerate(L1) if l.startswith('| 307 | 站点 ')]
assert len(hit) == 1, hit
i1 = hit[0]
assert L1[i1 + 1] == '', repr(L1[i1 + 1])
L1.insert(i1 + 1, ROW_TAIL)
s1n = '\n'.join(L1)

p2 = 'docs/rounds/README.md'
s2 = read(p2)
L2 = s2.split('\n')
old_count = 'Round 36 到 Round 307，共二百七十二份'
assert s2.count(old_count) == 1, s2.count(old_count)
L2[18] = L2[18].replace(old_count, 'Round 36 到 Round 308，共二百七十三份')
assert L2[18].count('Round 36 到 Round 308，共二百七十三份') == 1
tail_para = ' Round 308 用五笔数据将第 307 行接上、四份台账收口到 384,656，一条没红；三页里 map 长 909 字节、index 长 554、now 只长 9。这一轮在干跑里逮住一处顺序错：`index.html` 末句同一行里两处都含同一个档案名，先换前一处、后一处的锚串就没了、计数归零，改法是将两段合成一整串一次换；另将「切片要够长」落成了实数，锚串十个字节就写十三。'
assert L2[18].endswith('比先换字再数全页稳。')
L2[18] = L2[18] + tail_para
hit2 = [i for i, l in enumerate(L2) if l.startswith('| 307 | 2027-01-01 |')]
assert len(hit2) == 1, hit2
i2 = hit2[0]
assert L2[i2 + 1] == '', repr(L2[i2 + 1])
L2.insert(i2 + 1, '| 308 | 2027-01-01 | [round-308.md](round-308.md) | 索引两页接上第 307 行：补记页 100,053 → 101,341、主索引 113,573 → 114,610、份数句到二百七十二份（`14dd4be`）；站点三页一笔，map 接上第 307 行、到 90,877，now 四卡换 304–307、到 21,807，首页补 R307 一段、到 34,038（`1339f48`），十六页合计 384,656；四份描述型台账分两支收口（`2cff7ce` / `691ecdf`），建档 3,042（`a097feb`）；第六节轮次表补第 307 行。这一轮干跑逮住一处顺序坑：同一行里两处同名，须将两段合成一整串一次换。 |')
s2n = '\n'.join(L2)

print('index-tail', len(s1.encode()), '->', len(s1n.encode()))
print('README', len(s2.encode()), '->', len(s2n.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

write(p1, s1n)
write(p2, s2n)
