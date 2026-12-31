import hashlib, pathlib

def sz(p): return len(pathlib.Path(p).read_bytes())
def s1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'docs/reading-map.md': (66622, '6101232447ccf7a66970b4ad2d4497e52694992f'),
    'docs/site-nav-audit.md': (21156, '226a101e3ad124e8bf9c443c14998a857bf13063'),
}

RM_ADD = '''
Round 294 是一场跟着页脚走的收尾：`map.html` 接上第 293 行、到 77,908，`now.html` 四卡换到 290–293、到 21,934（两页同笔 `63c8cee`）；`index.html` 的份数到 258、`Latest` 末段补 R293 一笔、末句改指 `round-293`、到 26,973（`bcf4781`），同笔将页脚月份从 `December 2026` 换成 `January 2027`；`projects.html` 与 `writing.html` 的页脚同改、各短一字节、到 20,372 与 29,553（`7697eb5`）。索引两页接上第 292 行、到 82,707 与 102,298（`0b05b5f`），主索引份数句推到 Round 293 / 二百五十八份。四份描述型台账收口到十六页合计 363,130 → 364,471（+691 +135 +517 -1 -1），其中那两个「-1」正是页脚换词换掉的两个字母。'''

NAV_ADD = '''
- R294（2027-01-01）：`map.html` 轮次表接上第 293 行、到 77,908，`now.html` 的四张卡换到 290–293、到 21,934（两页同笔 `63c8cee`）；`index.html` 的份数到 258、`Latest` 补 R293 一笔、末句改指 `round-293`、到 26,973（`bcf4781`）；`projects.html` 与 `writing.html` 只改页脚月份、各短一字节、到 20,372 与 29,553（`7697eb5`）；本表五行的字节跟着换，nav 条数与缺口仍照 R256 实测值，事实未变。十六页合计 364,471。'''

OPS = {
    'docs/reading-map.md': [
        ('2027-01-01 当轮（Round 293）', '2027-01-01 当轮（Round 294）'),
        ('| 首页 | `index.html` | 26,456 | `a314f29` |', '| 首页 | `index.html` | 26,973 | `bcf4781` |'),
        ('| Projects | `projects.html` | 20,373 | `9407b9f` |', '| Projects | `projects.html` | 20,372 | `7697eb5` |'),
        ('| Writing | `writing.html` | 29,554 | `e0cb6d0` |', '| Writing | `writing.html` | 29,553 | `7697eb5` |'),
        ('| Map | `map.html` | 77,217 | `65d81b5` |', '| Map | `map.html` | 77,908 | `63c8cee` |'),
        ('| Now | `now.html` | 21,799 | `65d81b5` |', '| Now | `now.html` | 21,934 | `63c8cee` |'),
        ('| 101,670 字节 | 一轮一行，表体止于第 292 行 |', '| 102,298 字节 | 一轮一行，表体止于第 293 行 |'),
        ('| 81,585 字节，表行一百四十三条（含表头两行，数据 153–292，', '| 82,707 字节，表行一百四十四条（含表头两行，数据 153–293，'),
        ('| 站点仓 `map.html` 第六节 | 表体止于第 291 行 |', '| 站点仓 `map.html` 第六节 | 表体止于第 293 行 |'),
        ('`docs/publish-checks.md`（28,251 字节）', '`docs/publish-checks.md`（29,044 字节）'),
        ('`docs/shortlink-inventory.md`（26,612 字节）', '`docs/shortlink-inventory.md`（27,485 字节）'),
        ('剥缩进整步消失，干跑用的就是仓库里那份字节。另在 `docs/ci/` 补了一份 README，写清载荷怎么写、runner 怎么读、为何放在 `.github/workflows/` 之外——放在 workflows 里的 yml 会被当成工作流，放外面才是纯文本。',
         '剥缩进整步消失，干跑用的就是仓库里那份字节。另在 `docs/ci/` 补了一份 README，写清载荷怎么写、runner 怎么读、为何放在 `.github/workflows/` 之外——放在 workflows 里的 yml 会被当成工作流，放外面才是纯文本。' + RM_ADD),
    ],
    'docs/site-nav-audit.md': [
        ('| `index.html` | 26,456 |', '| `index.html` | 26,973 |'),
        ('| `projects.html` | 20,373 |', '| `projects.html` | 20,372 |'),
        ('| `writing.html` | 29,554 |', '| `writing.html` | 29,553 |'),
        ('| `map.html` | 77,217 |', '| `map.html` | 77,908 |'),
        ('R293 补第 292 行） |', 'R293 补第 292 行，R294 补第 293 行） |'),
        ('| `now.html` | 21,799 |', '| `now.html` | 21,934 |'),
        ('R293 复算 363,130。', 'R293 复算 363,130，R294 复算 364,471。'),
        ('nav 条数与缺口仍照 R256 实测值，事实未变。十六页合计 363,130。',
         'nav 条数与缺口仍照 R256 实测值，事实未变。十六页合计 363,130。' + NAV_ADD),
    ],
}

for p, (n, h) in EXPECT.items():
    assert sz(p) == n, (p, 'size', sz(p))
    assert s1(p) == h, (p, 'sha1', s1(p))

for p, ops in OPS.items():
    s = pathlib.Path(p).read_text(encoding='utf-8')
    for old, new in ops:
        c = s.count(old)
        assert c == 1, (p, 'count', c, old[:40])
        s = s.replace(old, new)
    pathlib.Path(p).write_text(s, encoding='utf-8')
    print(p, EXPECT[p][0], '->', len(s.encode()))
