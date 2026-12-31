import os, subprocess

def rd(p):
    return open(p, 'rb').read().decode('utf-8')

def wr(p, s):
    open(p, 'wb').write(s.encode('utf-8'))

def sub1(s, o, n, t):
    assert s.count(o) == 1, t + ': count=%d' % s.count(o)
    return s.replace(o, n)

def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    assert r.returncode == 0, (a, r.stderr)
    return r.stdout.strip()

PC = 'docs/publish-checks.md'
SL = 'docs/shortlink-inventory.md'
RM = 'docs/reading-map.md'
NA = 'docs/site-nav-audit.md'
SITE = '4af767e'

p = rd(PC)
assert p.endswith('。')
p += '''
Round 296 记的是三段式为什么不能换序。四份描述型台账里有三份要写「这一轮改后是多少字节」，而这个数只有提交真的落地之后才存在：从 `git ls-tree -l FETCH_HEAD` 里量到的才是页面，工作树里那份是待推的字。所以次序只能是先索引（字节自己算得出）、再站点页（同理）、最后台账（要等前两者落地）。R295 曾将三段压进一支载荷，靠载荷内部按阶段 `add`、`commit`、`push`，后面的阶段读工作树——一仓之内写得通，跨仓就断，因为主页仓的台账要等站点仓的提交号。

同一轮另开了一份方法页 `docs/rounds/how-a-round-works.md`。写它的动因是：这四份台账各自讲「哪一页是多少字节」，却没有一处讲「一刻钟里按什么次序动手」。方法页不重复数字，只写次序、两支台账的分法、判落地的三个信号（时间过去、`git log` 里有数据提交、`git ls-tree` 的字节对得上），以及 runner 必须放 `.github/workflows/` 这一条。数字会过时，次序不会。
'''
wr(PC, p)

s = rd(SL)
s = sub1(s, '时点：Round 295（2027-01-01）', '时点：Round 296（2027-01-01）', 't')
s = sub1(s, '（差额正是跨页共用的六十一枚）；页面合计 366,307 字节。', '（差额正是跨页共用的六十一枚）；页面合计 367,897 字节。', 'total')
s = sub1(s, '| `map.html` | 78,992 | 24 | 22 |', '| `map.html` | 80,028 | 24 | 22 |', 'r-map')
s = sub1(s, '| `now.html` | 22,010 | 26 | 24 |', '| `now.html` | 22,041 | 26 | 24 |', 'r-now')
s = sub1(s, '| `index.html` | 27,371 | 19 | 18 |', '| `index.html` | 27,894 | 19 | 18 |', 'r-idx')
s += '''
- Round 296 换数到 R296 截面：`map.html` 接上第 295 行、表后句改到第 295 行并注明这一行是 R296 补的、到 80,028；`now.html` 的四张卡从 291–294 换到 292–295，台账句改到 `round-295.md` / 二百六十份 / 一百四十六行 / 85,117 字节 / 第 295 行、到 22,041；`index.html` 的 `Latest` 补 R295 一段、末句改指 `round-295`、到 27,894；三页同一笔 `4af767e`。短链一处未增，仍是二百六十七处、去重一百七十一个。十六页合计 366,307 → 367,897（+1,590）。
'''
wr(SL, s)
print('A', os.path.getsize(PC), os.path.getsize(SL))

r = rd(RM)
r = sub1(r, '表里的字节数是 2027-01-01 当轮（Round 295）的 `wc -c` 实测值', '表里的字节数是 2027-01-01 当轮（Round 296）的 `wc -c` 实测值', 't')
r = sub1(r, '| 首页 | `index.html` | 27,371 | `7109788` |', '| 首页 | `index.html` | 27,894 | `%s` |' % SITE, 'p-index')
r = sub1(r, '| Map | `map.html` | 78,992 | `e971383` |', '| Map | `map.html` | 80,028 | `%s` |' % SITE, 'p-map')
r = sub1(r, '| Now | `now.html` | 22,010 | `e971383` |', '| Now | `now.html` | 22,041 | `%s` |' % SITE, 'p-now')
r = sub1(r, '| 主索引 | 同仓 `docs/rounds/README.md` | 102,863 字节 | 一轮一行，表体止于第 294 行 |', '| 主索引 | 同仓 `docs/rounds/README.md` | 103,380 字节 | 一轮一行，表体止于第 295 行 |', 'm-idx')
r = sub1(r, '| 补记 | 同仓 `docs/rounds/index-tail.md` | 83,859 字节，表行一百四十五条（含表头两行，数据 153–294，另有一行是第 225 行的归属订正） |', '| 补记 | 同仓 `docs/rounds/index-tail.md` | 85,117 字节，表行一百四十六条（含表头两行，数据 153–295，另有一行是第 225 行的归属订正） |', 'm-tail')
assert r.endswith('\n')
r += '''
Round 296 将三段式完整走了一遍：主页索引两页接上第 295 行、到 85,117 与 103,380（`ff7d8cf`），站点三页推前一轮——`map.html` 补第 295 行、到 80,028，`now.html` 四卡换到 292–295、台账句到 `round-295.md` / 二百六十份 / 一百四十六行 / 85,117 字节、到 22,041，`index.html` 的 `Latest` 补 R295 一段、末句改指 `round-295`、到 27,894（三页同一笔 `4af767e`），四份描述型台账分两支收口到十六页合计 366,307 → 367,897（+1,036 +31 +523）。另开一份方法页 `docs/rounds/how-a-round-works.md`，讲次序、两支分法与判落地的三个信号，不重复数字。
'''
wr(RM, r)

a = rd(NA)
a = sub1(a, '| `index.html` | 27,371 | 16 | — |', '| `index.html` | 27,894 | 16 | — |', 'n-index')
a = sub1(a, '| `map.html` | 78,992 | 12 |', '| `map.html` | 80,028 | 12 |', 'n-map')
a = sub1(a, 'R295 补第 294 行）', 'R295 补第 294 行，R296 补第 295 行）', 'n-note')
a = sub1(a, '| `now.html` | 22,010 | 11 | — （首页写作 `./`） |', '| `now.html` | 22,041 | 11 | — （首页写作 `./`） |', 'n-now')
a = sub1(a, 'R295 复算 366,307。', 'R295 复算 366,307，R296 复算 367,897。', 'n-total')
assert a.endswith('\n')
a += '''- R296（2027-01-01）：`map.html` 轮次表接上第 295 行、到 80,028，`now.html` 的四张卡换到 292–295、到 22,041，`index.html` 的 `Latest` 补 R295 一段、末句改指 `round-295`、到 27,894（三页同笔 `4af767e`）；本表十六行的字节跟着换，nav 条数与缺口一栏未动，十六页合计到 367,897。
'''
wr(NA, a)
print('B', os.path.getsize(RM), os.path.getsize(NA))

sh('git', 'add', PC, SL)
sh('git', 'commit', '-q', '-m', 'round-296: ledgers A to 367,897')
sh('git', 'add', RM, NA)
sh('git', 'commit', '-q', '-m', 'round-296: ledgers B to 367,897')
sh('git', 'push', '-q', 'origin', 'main')
print('pushed', sh('git', 'rev-parse', '--short', 'HEAD'))
