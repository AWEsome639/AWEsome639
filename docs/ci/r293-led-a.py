import hashlib, pathlib

def size(p): return len(pathlib.Path(p).read_bytes())
def sha1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'docs/publish-checks.md': (27069, 'a7083f5134a154315e3c76ec72269fff3b4962d9'),
    'docs/shortlink-inventory.md': (25830, 'd7992ed03634f65c94ed597c1b1d792232ad7deb'),
}

OPS = {
    'docs/publish-checks.md': [
        ('，主页索引两页一笔（`35e552b`）。\n', "，主页索引两页一笔（`35e552b`）。\n\nRound 293 将载荷改成纯 `.py` 脚本，不再套 `<<'PY'` 外壳。理由朴素：R292 那支 runner 要在载荷里切开 here-doc、逐行剥十格，剥错一格就是 `IndentationError`；改成脚本后，runner 只剩两行——`pathlib.Path('docs/ci/<name>.py').read_text()` 取文件，`exec(compile(...))` 执行，既没有缩进要剥，也没有 `PY` 要数。外壳消失，载荷在本机就能 `python3` 直接跑，跑的是与仓库里同一份字节，干跑不必另抄一遍。\n\n第二处是 EXPECT 的双闸位置没动，只把口径落成 `docs/ci/README.md`：`size` 与 `sha1` 各自断言，任一不等即停。这一轮前四支载荷（主页索引一支、站点两页一支、首页一支）先行落地，全是一次过闸，`content.size` 与本机 `wc -c` 逐字节相等，也没有 R292 那种末尾换行的一字节小差——脚本由生成器写出时末行本就带换行，原样贴入 GitHub 不再补。另记一条：`docs/ci/` 与 `ci/` 这两个目录名分属两仓，跑之前先认准在哪一仓，runner 里的路径写错，`FileNotFoundError` 会比断言早一步停下来，看着像数据问题，其实是路径。\n"),
    ],
    'docs/shortlink-inventory.md': [
        ('时点：Round 292（2027-01-01）。', '时点：Round 293（2027-01-01）。'),
        ('页面合计 362,168 字节。', '页面合计 363,130 字节。'),
        ('| `map.html` | 76,659 | 24 | 22 |', '| `map.html` | 77,217 | 24 | 22 |'),
        ('| `now.html` | 21,767 | 26 | 24 |', '| `now.html` | 21,799 | 26 | 24 |'),
        ('| `index.html` | 26,084 | 19 | 18 |', '| `index.html` | 26,456 | 19 | 18 |'),
        ('十六页合计 361,186 → 362,168（+493 +73 +416）。', '十六页合计 361,186 → 362,168（+493 +73 +416）。\n- Round 293 换数到 R293 截面：`map.html` 接上第 292 行、表后句改到第 292 行并注明这一行是 R293 补的、到 77,217（长 558 字节，几乎全在新增那一行与表后那半句）；`now.html` 的四张卡从 288–291 换到 289–292、到 21,799（比挤掉的 288 那张长 32 字节，四张卡各自的号数不变）；两页同一笔 `65d81b5`。`index.html` 的 `Latest` 末段补 R292 一笔、份数到 257、末句改指 `round-292`、到 26,456（`a314f29`）；索引两页接上第 291 行、到 81,585 与 101,670（`9670a21`），主索引份数句推到 Round 292 / 二百五十七份，补记页「号与字节的取法」添了第五条、记的是 CI 落库那四句尾段。十六页合计 362,168 → 363,130（+558 +32 +372）。'),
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
