import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def write(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


TAIL_ROW = (
    '| 307 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-307.md` | '
    '索引两页接上第 306 行（补记页表行一百五十六 → 一百五十七条、主索引份数句推到 Round 306 / 二百七十一份），'
    '「维护口径」这一轮未添；站点三页一笔：map 补第 306 行、到 89,968、表后句改到 306 并注明这一行是 R307 补的，'
    'now 四卡换 303–306、台账句到 `round-306.md` / 一百五十七条 / 十万零五十三字节 / 第 306 行、到 21,798，'
    '首页 `Latest` 补 R306 一段、到 33,484；四份描述型台账分两支收口到 383,184；末者建档。'
    '这一轮没有新错，只把一条做法写进核对单：同名文件在一页里出现两次时，改行、不数总数 | '
    'index-tail 98,618 → 100,053、主索引 112,287 → 113,573 · `1b6b0f6`；'
    'map 89,012 → 89,968、now 21,807 → 21,798、index 32,808 → 33,484 · `2838fe5`；'
    '核对单 41,967 → 42,924、短链总账 34,557 → 35,115 · `5f7beba`；'
    '阅读地图 75,871 → 76,499、导航审计 27,716 → 28,267 · `d8433c3`；'
    'round-307 新建 2,836 · `dc38396` |'
)

TAIL_ANCHOR = '| 306 | 站点 '

IDX_ROW = (
    '| 307 | 2027-01-01 | [round-307.md](round-307.md) | '
    '索引两页接上第 306 行：补记页 98,618 → 100,053、主索引 112,287 → 113,573、份数句到二百七十一份'
    '（`1b6b0f6`）；站点三页一笔，map 接上第 306 行、到 89,968，now 四卡换 303–306、到 21,798，'
    '首页补 R306 一段、到 33,484（`2838fe5`），十六页合计 383,184；四份描述型台账分两支收口'
    '（`5f7beba` / `d8433c3`），建档 2,836（`dc38396`）；第六节轮次表补第 306 行。'
    '这一轮没有新错，只把一条做法写进核对单：同名文件改行、不数总数。 |'
)

IDX_ANCHOR = '| 306 | 2027-01-01 | [round-306.md](round-306.md) |'

TAIL_SENT = '断言的数要按页面里本来有几处来定。'
TAIL_ADD = (
    ' Round 307 用五笔数据将第 306 行接上、四份台账收口到 383,184，一条没红；'
    '三页里 map 长 956 字节、index 长 676、now 反而短了 9（新卡比挤掉的那张短，连着三轮变短，不是回归）。'
    '这一轮没出新错，只把一条做法定下来：一页里同名文件出现两次时，改行、不数总数——'
    '删旧卡写成整行过滤、再断言恰少一行，比先换字再数全页稳。'
)

# --- 补记页 ---
p = 'docs/rounds/index-tail.md'
s = read(p)
L = s.split('\n')
hit = [i for i, l in enumerate(L) if l.startswith(TAIL_ANCHOR)]
assert len(hit) == 1, hit
j = hit[0]
assert L[j + 1] == '', repr(L[j + 1])
L.insert(j + 1, TAIL_ROW)
s = '\n'.join(L)
assert s.count(TAIL_ROW) == 1
write(p, s)

# --- 主索引 ---
p = 'docs/rounds/README.md'
s = read(p)
assert s.count('Round 36 到 Round 306，共二百七十一份') == 1
s = s.replace('Round 36 到 Round 306，共二百七十一份', 'Round 36 到 Round 307，共二百七十二份')
assert s.count(TAIL_SENT) == 1
s = s.replace(TAIL_SENT, TAIL_SENT + TAIL_ADD)
assert s.count(IDX_ANCHOR) == 1
pos = s.index(IDX_ANCHOR)
end = s.index('\n', pos)
s = s[:end + 1] + IDX_ROW + '\n' + s[end + 1:]
assert s.count(IDX_ROW) == 1
write(p, s)

for q in ('docs/rounds/index-tail.md', 'docs/rounds/README.md'):
    n = len(read(q).encode())
    print(q, n)
    if os.environ.get('DRY'):
        pass
if os.environ.get('DRY'):
    sys.exit(0)
