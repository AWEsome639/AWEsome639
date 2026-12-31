import os, subprocess
TAIL = 'docs/rounds/index-tail.md'
IDX = 'docs/rounds/README.md'
ROW_TAIL = '| 295 | 站点 `map.html`、`now.html`、`index.html`、`projects.html`、`writing.html`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-295.md` | 第十八遍里第一次将手伸到页脚：十三页的日期行原本三种写法，一并收成一句 `Last updated January 2027`，换词两页字节不动、换年月句三页各长二十一字节、八页在 `</footer>` 前插行各长二十九或三十一；站点 map 补第 294 行、now 四卡换 291–294、首页 `Latest` 补 R294 一段；索引两页接上第 294 行（补记页一百四十四 → 一百四十五条、主索引份数句推到 Round 294 / 二百五十九份）；四份描述型台账分两支收口到 366,307；末者建档 | index-tail 82,707 → 83,859、主索引 102,298 → 102,863 · `8eb5520`；map 77,908 → 78,992、now 21,934 → 22,010 · `81c99de`；index 26,973 → 27,371 · `7109788`；十三页日期行 · `e971383`；核对单 29,044 → 30,573、短链总账 27,485 → 28,205 · `e742e9d`；阅读地图 67,374 → 68,246、导航审计 21,706 → 22,322 · `e182555`；round-295 新建 4,630 · `2afabb9` |'
ROW_IDX = '| 295 | 2027-01-01 | [round-295.md](round-295.md) | 索引两页接上第 294 行：补记页 82,707 → 83,859、主索引 102,298 → 102,863、份数句到二百五十九份（`8eb5520`）；站点三笔，map 77,908 → 78,992 与 Now 21,934 → 22,010（`81c99de`）、首页 26,973 → 27,371（`7109788`）、十三页的日期行一起收口成 `Last updated January 2027`（`e971383`）；四份描述型台账分两支收口到十六页合计 366,307（`e742e9d` / `e182555`）；建档 4,630（`2afabb9`） |'

def rd(p):
    return open(p, 'rb').read().decode('utf-8')

def wr(p, s):
    open(p, 'wb').write(s.encode('utf-8'))

def sub1(s, o, n, t):
    assert s.count(o) == 1, t + ': count=%d' % s.count(o)
    return s.replace(o, n)

def ins(s, a, l, t):
    assert s.count(a) == 1, t + ': count=%d' % s.count(a)
    return s.replace(a, a + '\n' + l, 1)

def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    assert r.returncode == 0, (a, r.stderr)
    return r.stdout.strip()

t = rd(TAIL)
t = ins(t, '| 294 | 站点 `map.html`、`now.html`、`index.html`、`projects.html`、`writing.html`', ROW_TAIL, 'tail')
wr(TAIL, t)

m = rd(IDX)
m = sub1(m, 'Round 36 到 Round 294，共二百五十九份', 'Round 36 到 Round 295，共二百六十份', 'cnt')
m = ins(m, '| 294 | 2027-01-01 | [round-294.md](round-294.md) |', ROW_IDX, 'row')
wr(IDX, m)

assert rd(TAIL).count('| 295 | 站点') == 1, 'tail row missing'
assert rd(IDX).count('| 295 | 2027-01-01 |') == 1, 'idx row missing'
print('index-tail', os.path.getsize(TAIL), 'README', os.path.getsize(IDX))

sh('git', 'add', TAIL, IDX)
sh('git', 'commit', '-q', '-m', 'round-296: index pages to 295')
sh('git', 'push', '-q', 'origin', 'main')
print('pushed', sh('git', 'rev-parse', '--short', 'HEAD'))
