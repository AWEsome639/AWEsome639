import os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))


def rd(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


def one(lines, pred, what):
    hits = [i for i, l in enumerate(lines) if pred(l)]
    assert len(hits) == 1, '%s: %d hits' % (what, len(hits))
    return hits[0]


# ---------- index-tail.md ----------
p = 'docs/rounds/index-tail.md'
s = rd(p)
row301 = (
    '| 301 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-301.md` | '
    '索引两页接上第 300 行（补记页表行一百五十 → 一百五十一条、主索引份数句推到 Round 300 / 二百六十五份），'
    '「维护口径」又添一条「一行一轮只记当真落地的事」；站点三页一笔：map 补第 300 行、到 84,356（整百那一行列目最长，'
    '长 946 字节）、表后句改到 300 并注明这一行是 R301 补的，Now 四卡换 297–300、到 21,740，首页 `Latest` 补 R300 一段、'
    '到 30,132；四份描述型台账分两支收口到 374,162；末者建档。另有两笔 runner 修正，单行 `run` 段被 YAML 断在冒号加空格上 '
    '| index-tail 90,316 → 91,795、主索引 106,118 → 106,790 · `efeebb6`；map 83,410 → 84,356、now 21,733 → 21,740、'
    'index 29,811 → 30,132 · `da4f5be`；核对单 36,939 → 38,070、短链总账 31,268 → 31,811 · `dcdfa56`；'
    '阅读地图 71,275 → 72,079、导航审计 24,707 → 25,190 · `9a2edae`；round-301 新建 3,285 · `9b97aa6` |'
)
lines = s.split('\n')
i = one(lines, lambda l: l.startswith('| 300 | 站点 '), 'tail row 300')
assert lines[i + 1] == '', repr(lines[i + 1])
lines.insert(i + 1, row301)

j = one(lines, lambda l: l.startswith('- 一行一轮只记当真落地的事'), '口径 last bullet')
lines.insert(j + 1, '- 交给 Actions 的 yml，先在本机交给解析器解一遍再推；解不开就是「没跑」，而推文件那笔照旧成功，别拿它当跑过。`run` 段一律 `run: |` 块标量，一句一行。')
s2 = '\n'.join(lines)
assert s2.count('| 301 | 站点 ') == 1
wr(p, s2)
print('index-tail', len(s.encode()), '->', len(s2.encode()))

# ---------- rounds/README.md ----------
p = 'docs/rounds/README.md'
s = rd(p)
old = 'Round 36 到 Round 300，共二百六十五份'
new = 'Round 36 到 Round 301，共二百六十六份'
assert s.count(old) == 1
s = s.replace(old, new)

lines = s.split('\n')
k = one(lines, lambda l: l.startswith('Round 36 到 Round 301，共二百六十六份'), '份数句')
lines[k] = lines[k].rstrip('\n') + (
    ' Round 301 用五笔数据将第 300 行接上、四份台账收口到 374,162，一条红跑都没有，'
    '两条经验都落在核对单里：runner 的 `run` 段若写成单行，命令里的冒号加空格会把 YAML 断在那里、Actions 连运行都不登记；'
    '重推一份内容没改过的 yml 不会变好，得先改内容再推。'
)

i = one(lines, lambda l: l.startswith('| 300 | 2027-01-01 | [round-300.md]'), '主索引表末行')
row = (
    '| 301 | 2027-01-01 | [round-301.md](round-301.md) | 索引两页接上第 300 行：补记页 90,316 → 91,795、'
    '主索引 106,118 → 106,790、份数句到二百六十五份（`efeebb6`），「维护口径」另添一条「一行一轮只记当真落地的事」；'
    '站点三页一笔，map 接上第 300 行、到 84,356，now 四卡换 297–300、到 21,740，首页补 R300 一段、到 30,132（`da4f5be`），'
    '十六页合计 374,162；四份描述型台账分两支收口（`dcdfa56` / `9a2edae`），建档 3,285（`9b97aa6`）；'
    '第六节轮次表补第 300 行。另有两笔 runner 修正（`0e609ec` / `4eeb538`）：单行 `run` 段被 YAML 断在冒号加空格上。 |'
)
assert lines[i + 1] == '', repr(lines[i + 1])
lines.insert(i + 1, row)
s2 = '\n'.join(lines)
assert s2.count('| 301 | 2027-01-01 |') == 1
wr(p, s2)
print('main-index', len(s.encode()), '->', len(s2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
