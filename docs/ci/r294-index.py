import hashlib, pathlib

def sz(p): return len(pathlib.Path(p).read_bytes())
def s1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'docs/rounds/index-tail.md': (81585, '6de201edaab6113b16e27ebb31cdf186c6bbfb43'),
    'docs/rounds/README.md': (101670, '879cd19828c44ff1ab504789f08223245f27c83e'),
}

ROW_TAIL = '| 293 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/ci/README.md`、`docs/rounds/round-293.md` | 索引两页接上第 292 行（补记页一百四十二 → 一百四十三条、主索引份数句推到 Round 292 / 二百五十七份）；载荷改纯 `.py`：runner 只剩取文件与 `exec` 两行，剥缩进整步消失，本机干跑与 Actions 跑的是同一份字节，`docs/ci/README.md` 把两层分工、三段结构与核验次序写清；站点 map 补第 292 行、Now 四卡换 289–292、首页份数到 257；四份描述型台账分两支收口到 363,130，核对单补两仓路径之别；末者建档，另以等宽替换将自述字节改成 4,575 | index-tail 80,091 → 81,585、主索引 101,098 → 101,670 · `9670a21`；map 76,659 → 77,217、now 21,767 → 21,799 · `65d81b5`；index 26,084 → 26,456 · `a314f29`；四份台账 · `5c4db19` 与 `1d2f485`；round-293 新建 4,575 · `99d4f242` |'

ROW_MAIN = '| 293 | 2027-01-01 | [round-293.md](round-293.md) | 索引两页接上第 292 行：补记页 80,091 → 81,585、主索引 101,098 → 101,670、份数句到二百五十七份（`9670a21`）；载荷改纯 `.py`、runner 只剩取文件与 `exec` 两行，分层写进 `docs/ci/README.md`（`c49b57b`）；站点三页到 77,217 / 21,799 / 26,456（`65d81b5` / `a314f29`）；四份描述型台账收口到 363,130（`5c4db19` / `1d2f485`）；建档 4,575（`99d4f242`）、等宽替换订正（`6221d09`） |'

OPS = {
    'docs/rounds/index-tail.md': [
        ('round-292 新建 4,741 · `28b51c6` |',
         'round-292 新建 4,741 · `28b51c6` |\n' + ROW_TAIL),
    ],
    'docs/rounds/README.md': [
        ('Round 36 到 Round 292，共二百五十七份',
         'Round 36 到 Round 293，共二百五十八份'),
        ('Round 292 之后又添了第五条，记的是 CI 落库那四句尾段。',
         'Round 292 之后又添了第五条，记的是 CI 落库那四句尾段。Round 293 起载荷换成纯 `.py` 脚本，runner 只留取文件与 `exec` 两行，剥缩进那一步不再有。'),
        ('建档 4,741（`28b51c6`） |',
         '建档 4,741（`28b51c6`） |\n' + ROW_MAIN),
    ],
}

for p, (n, h) in EXPECT.items():
    assert sz(p) == n, (p, 'size', sz(p))
    assert s1(p) == h, (p, 'sha1', s1(p))

for p, ops in OPS.items():
    s = pathlib.Path(p).read_text(encoding='utf-8')
    for old, new in ops:
        c = s.count(old)
        assert c == 1, (p, 'count', c, old[:50])
        s = s.replace(old, new)
    pathlib.Path(p).write_text(s, encoding='utf-8')
    print(p, EXPECT[p][0], '->', len(s.encode()))
