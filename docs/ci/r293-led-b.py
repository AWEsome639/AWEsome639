import hashlib, pathlib

def size(p): return len(pathlib.Path(p).read_bytes())
def sha1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'docs/reading-map.md': (65779, 'ee821f8f64211b6f63258d1d69092d994a9317a0'),
    'docs/site-nav-audit.md': (20719, 'c523548c1828805a74aea274cbc22fbf551fb1a7'),
}

OPS = {
    'docs/reading-map.md': [
        ('（Round 292）的 `wc -c` 实测值', '（Round 293）的 `wc -c` 实测值'),
        ('| 首页 | `index.html` | 26,084 | `c9b113d` |', '| 首页 | `index.html` | 26,456 | `a314f29` |'),
        ('| Map | `map.html` | 76,659 | `e10077f` |', '| Map | `map.html` | 77,217 | `65d81b5` |'),
        ('| Now | `now.html` | 21,767 | `e10077f` |', '| Now | `now.html` | 21,799 | `65d81b5` |'),
        ('| 101,098 字节 | 一轮一行，表体止于第 291 行 |', '| 101,670 字节 | 一轮一行，表体止于第 292 行 |'),
        ('| 80,091 字节，表行一百四十二条（含表头两行，数据 153–291，另有一行是第 225 行的归属订正） |', '| 81,585 字节，表行一百四十三条（含表头两行，数据 153–292，另有一行是第 225 行的归属订正） |'),
        ('`docs/publish-checks.md`（27,069 字节）', '`docs/publish-checks.md`（28,251 字节）'),
        ('`docs/shortlink-inventory.md`（25,830 字节）', '`docs/shortlink-inventory.md`（26,612 字节）'),
        ('载荷与执行自此分开，核对单第七段记了这条。', '载荷与执行自此分开，核对单第七段记了这条。\n\nRound 293 走第十五遍，次序未动，改的是载荷的形状。索引两页接上第 291 行，补记页 80,091 → 81,585、主索引 101,098 → 101,670（`9670a21`），补记页「号与字节的取法」添了第五条，讲 CI 落库的四句尾段不可省；站点两页跟到 77,217 / 21,799（`65d81b5`），首页到 26,456（`a314f29`）；四份描述型台账与核对单收口到十六页合计 363,130（+558 +32 +372）。这一轮将载荷从「here-doc 外壳 + 剥十格」改成纯 `.py` 脚本：runner 只剩取文件与 `exec` 两行，剥缩进整步消失，干跑用的就是仓库里那份字节。另在 `docs/ci/` 补了一份 README，写清载荷怎么写、runner 怎么读、为何放在 `.github/workflows/` 之外——放在 workflows 里的 yml 会被当成工作流，放外面才是纯文本。'),
    ],
    'docs/site-nav-audit.md': [
        ('| `index.html` | 26,084 | 16 | — |', '| `index.html` | 26,456 | 16 | — |'),
        ('| `map.html` | 76,659 | 12 | —', '| `map.html` | 77,217 | 12 | —'),
        ('R292 补第 291 行） |', 'R292 补第 291 行，R293 补第 292 行） |'),
        ('| `now.html` | 21,767 | 11 | — （首页写作 `./`） |', '| `now.html` | 21,799 | 11 | — （首页写作 `./`） |'),
        ('R292 复算 362,168。', 'R292 复算 362,168，R293 复算 363,130。'),
        ('事实未变。十六页合计 362,168。', '事实未变。十六页合计 362,168。\n- R293（2027-01-01）：`map.html` 轮次表接上第 292 行、到 77,217，`now.html` 的四张卡换到 289–292、到 21,799（两页同笔 `65d81b5`）；`index.html` 的份数到 257、`Latest` 补 R292 一笔、末句改指 `round-292`、到 26,456（`a314f29`）；本表三行的字节跟着换，nav 条数与缺口仍照 R256 实测值，事实未变。十六页合计 363,130。'),
    ],
}

for p, (sz, h) in EXPECT.items():
    assert size(p) == sz, (p, 'size', size(p), sz)
    assert sha1(p) == h, (p, 'sha1', sha1(p))

for p, ops in OPS.items():
    s = pathlib.Path(p).read_text(encoding='utf-8')
    for old, new in ops:
        c = s.count(old)
        assert c == 1, (p, 'count', c, old[:60])
        s = s.replace(old, new)
    pathlib.Path(p).write_text(s, encoding='utf-8')
    print(p, EXPECT[p][0], '->', len(s.encode()))
