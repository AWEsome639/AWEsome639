import os, pathlib, subprocess

DRY = os.environ.get('DRY') == '1'

def read(p):
    return pathlib.Path(p).read_text(encoding='utf-8')

def write(p, t):
    pathlib.Path(p).write_text(t, encoding='utf-8')

def sz(p):
    return pathlib.Path(p).stat().st_size

def commit(paths, msg):
    subprocess.run(['git', 'config', 'user.name', 'Zile WANG'], check=True)
    subprocess.run(['git', 'config', 'user.email', '629469514@qq.com'], check=True)
    subprocess.run(['git', 'add'] + list(paths), check=True)
    subprocess.run(['git', 'commit', '-m', msg], check=True)
    if DRY:
        print('DRY committed:', msg)
        return
    for _ in range(3):
        if subprocess.run(['git', 'push', 'origin', 'HEAD:main']).returncode == 0:
            return
        subprocess.run(['git', 'pull', '--rebase', '-q', 'origin', 'main'])
    raise SystemExit('push failed: ' + msg)

def check(p, want):
    got = sz(p)
    assert got == want, (p, got, want)
    print('ok', p, got)

PC = 'docs/publish-checks.md'; SL = 'docs/shortlink-inventory.md'
RM = 'docs/reading-map.md'; NV = 'docs/site-nav-audit.md'

check(PC, 29044)
check(SL, 27485)

PC_ADD = ('\n\nRound 295 将「会过期的字」这一条从三页推到十六页。R294 只碰到 `index.html`、`projects.html`、`writing.html` 三页，'
 '另十三页没有那一行；这一轮补的不是同一句话，而是各页 footer 里原本就躺着的东西：`now.html` 与 `onemore.html` 写「最后更新：2026-12-31」，'
 '`map.html`、`repos.html`、`stack.html` 起头挂一个光秃秃的「2026 ·」，剩下八页（`404.html`、`colophon.html`、`gallery.html`、`essays.html` 与四篇 Essay）一句日期都没有。'
 '三种情形三种改法：前两页换词、后三页将「2026 ·」换成年月句、八页在 `</footer>` 前插一行，统一成 `Last updated January 2027.`。\n\n'
 '这一轮值得记的是「插一行」那一步的锚。`</footer>` 在十六页里各出现一次，缩进却有两种（首页那一类缩两格、Essay 那一类顶格），'
 '所以插入时先取闭合标签行自身的缩进再加两格，不写死四个空格；插入的那一行二十六个字母，加缩进与换行才是三十一或二十九字节。'
 '另记一笔：`now.html` 与 `onemore.html` 换词后字节完全不动（「最后更新：2026-12-31 · 」与「Last updated January 2027 · 」都是二十九字节），'
 '`map.html` 一类的「2026 · 」换成年月句则长二十一字节——同是日期行，一处零增量、一处正增量、再加 R294 那三处负增量，三种都要记账，'
 '否则下一轮对账时说不清这 1,836 字节里哪一截是内容、哪一截只是日子换了个写法。')

t = read(PC)
assert t.rstrip().endswith('前后对照写进逐轮一行。')
write(PC, t + PC_ADD)
check(PC, 30573)

t = read(SL)
old = '时点：Round 294（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 364,471 字节。'
assert t.count(old) == 1
t = t.replace(old, '时点：Round 295（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 366,307 字节。')

NEW = {'map.html': 78992, 'gallery.html': 35440, 'writing.html': 29553, 'now.html': 22010, 'projects.html': 20372,
 'index.html': 27371, 'repos.html': 18372, 'stack.html': 17754, 'essay-harness.html': 16267, 'colophon.html': 16459,
 'essays.html': 15872, 'essay-payoff.html': 14936, 'essay-gates.html': 13978, 'essay-harness-cost.html': 13886,
 'onemore.html': 13616, '404.html': 11429}
OLD = {'map.html': 77908, 'gallery.html': 35409, 'writing.html': 29553, 'now.html': 21934, 'projects.html': 20372,
 'index.html': 26973, 'repos.html': 18351, 'stack.html': 17733, 'essay-harness.html': 16238, 'colophon.html': 16430,
 'essays.html': 15843, 'essay-payoff.html': 14907, 'essay-gates.html': 13949, 'essay-harness-cost.html': 13857,
 'onemore.html': 13616, '404.html': 11398}
for f in NEW:
    if NEW[f] == OLD[f]:
        continue
    o = '| `%s` | %s |' % (f, format(OLD[f], ','))
    assert t.count(o) == 1, o
    t = t.replace(o, '| `%s` | %s |' % (f, format(NEW[f], ',')))

SL_ADD = ('\n- Round 295 换数到 R295 截面：`map.html` 接上第 294 行、表后句改到第 294 行并注明这一行是 R295 补的、到 78,992；'
 '`now.html` 的四张卡从 290–293 换到 291–294、到 22,010（比挤掉的 290 那张长 76 字节，四张卡各自的号数不变）；两页同一笔 `81c99de`。'
 '另十三页的日期行一起收口：`index.html` 的 `Latest` 补 R294 一段、末句改指 `round-294`、到 27,371（`7109788`）；'
 '`map.html`、`repos.html`、`stack.html` 的「2026 ·」换成年月句、各长二十一字节，`now.html` 与 `onemore.html` 换词后字节不动，'
 '八页在 `</footer>` 前各插一行日期句（`e971383`）。十六页合计 364,471 → 366,307（+1,836）。')
t = t.rstrip('\n') + SL_ADD + '\n'
write(SL, t)
check(SL, 28205)

commit([PC, SL], 'round-295: ledgers A to 366,307')

check(RM, 67374)
check(NV, 21706)

NEW2 = {'index.html': (27371, '7109788'), 'projects.html': (20372, '7697eb5'), 'onemore.html': (13616, 'e971383'),
 'writing.html': (29553, '7697eb5'), 'essays.html': (15872, 'e971383'), 'stack.html': (17754, 'e971383'),
 'gallery.html': (35440, 'e971383'), 'map.html': (78992, 'e971383'), 'repos.html': (18372, 'e971383'),
 'colophon.html': (16459, 'e971383'), 'now.html': (22010, 'e971383'), '404.html': (11429, 'e971383'),
 'essay-harness.html': (16267, 'e971383'), 'essay-harness-cost.html': (13886, 'e971383'),
 'essay-gates.html': (13978, 'e971383'), 'essay-payoff.html': (14936, 'e971383')}
OLD2 = {'index.html': (26973, 'bcf4781'), 'projects.html': (20372, '7697eb5'), 'onemore.html': (13616, 'ba294ae'),
 'writing.html': (29553, '7697eb5'), 'essays.html': (15843, '69c2254'), 'stack.html': (17733, 'a174101'),
 'gallery.html': (35409, 'e0cb6d0'), 'map.html': (77908, '63c8cee'), 'repos.html': (18351, 'ed60730'),
 'colophon.html': (16430, 'e0cb6d0'), 'now.html': (21934, '63c8cee'), '404.html': (11398, '451900f'),
 'essay-harness.html': (16238, 'be2fd2a'), 'essay-harness-cost.html': (13857, 'e8b7630'),
 'essay-gates.html': (13949, 'fbe1b39'), 'essay-payoff.html': (14907, '1dd456b')}

t = read(RM)
o = '表里的字节数是 2027-01-01 当轮（Round 294）的 `wc -c` 实测值'
assert t.count(o) == 1
t = t.replace(o, '表里的字节数是 2027-01-01 当轮（Round 295）的 `wc -c` 实测值')
for f, (b, s) in NEW2.items():
    ob, os_ = OLD2[f]
    if (b, s) == (ob, os_):
        continue
    o = '| `%s` | %s | `%s` |' % (f, format(ob, ','), os_)
    assert t.count(o) == 1, o
    t = t.replace(o, '| `%s` | %s | `%s` |' % (f, format(b, ','), s))
o = '| 主索引 | 同仓 `docs/rounds/README.md` | 102,298 字节 | 一轮一行，表体止于第 293 行 |'
assert t.count(o) == 1
t = t.replace(o, '| 主索引 | 同仓 `docs/rounds/README.md` | 102,863 字节 | 一轮一行，表体止于第 294 行 |')
o = '| 补记 | 同仓 `docs/rounds/index-tail.md` | 82,707 字节，表行一百四十四条（含表头两行，数据 153–293，另有一行是第 225 行的归属订正） |'
assert t.count(o) == 1
t = t.replace(o, '| 补记 | 同仓 `docs/rounds/index-tail.md` | 83,859 字节，表行一百四十五条（含表头两行，数据 153–294，另有一行是第 225 行的归属订正） |')
o = '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 293 行 |'
assert t.count(o) == 1
t = t.replace(o, '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 294 行 |')
o = '`docs/publish-checks.md`（29,044 字节）'
assert t.count(o) == 1
t = t.replace(o, '`docs/publish-checks.md`（30,573 字节）')
o = '`docs/shortlink-inventory.md`（27,485 字节）'
assert t.count(o) == 1
t = t.replace(o, '`docs/shortlink-inventory.md`（28,205 字节）')

RM_ADD = ('\n\nRound 295 走第十八遍，第一次将手伸到页脚。站点三笔（`81c99de` / `7109788` / `e971383`）：'
 '`map.html` 接上第 294 行、表后句改到第 294 行并注明这一行是 R295 补的、到 78,992；'
 '`now.html` 四卡换到 291–294、台账句改到 `round-294.md` / 二百五十九份 / 一百四十五行 / 83,859 字节、到 22,010；'
 '`index.html` 的 `Latest` 补 R294 一段、末句改指 `round-294`、到 27,371；'
 '十三页的日期行一起收口——`map.html`、`repos.html`、`stack.html` 的「2026 ·」换成年月句各长二十一字节，'
 '`now.html` 与 `onemore.html` 换词后字节不动，八页在 `</footer>` 前各插一行日期句，十六页合计 364,471 → 366,307（+1,836）。'
 '台账两页子（`publish-checks` 30,573、`shortlink-inventory` 28,205）同本轮收口，主索引与补记页跟到 102,863 / 83,859。')
t = t.rstrip('\n') + RM_ADD + '\n'
write(RM, t)
check(RM, 68246)

t = read(NV)
for f, (b, _s) in NEW2.items():
    ob = OLD2[f][0]
    if b == ob:
        continue
    o = '| `%s` | %s |' % (f, format(ob, ','))
    assert t.count(o) == 1, o
    t = t.replace(o, '| `%s` | %s |' % (f, format(b, ',')))
o = '，R293 补第 292 行，R294 补第 293 行）'
assert t.count(o) == 1
t = t.replace(o, '，R293 补第 292 行，R294 补第 293 行，R295 补第 294 行）')
o = 'R294 复算 364,471。'
assert t.count(o) == 1
t = t.replace(o, 'R294 复算 364,471，R295 复算 366,307。')

NV_ADD = ('\n- R295（2027-01-01）：`map.html` 轮次表接上第 294 行、到 78,992（`81c99de`），`now.html` 的四张卡换到 291–294、到 22,010，'
 '`index.html` 的 `Latest` 补 R294 一段、末句改指 `round-294`、到 27,371（`7109788`）；'
 '十三页的日期行一起收口，`map.html`、`repos.html`、`stack.html` 换成年月句各长二十一字节，`now.html` 与 `onemore.html` 换词后字节不动，'
 '八页在 `</footer>` 前各插一行（`e971383`）；本表十六行的字节跟着换，nav 条数与缺口一栏未动，十六页合计到 366,307。')
t = t.rstrip('\n') + NV_ADD + '\n'
write(NV, t)
check(NV, 22322)

commit([RM, NV], 'round-295: ledgers B to 366,307')
print('done')
