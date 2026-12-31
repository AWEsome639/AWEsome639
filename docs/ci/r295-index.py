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

ROW_IT = ('| 294 | 站点 `map.html`、`now.html`、`index.html`、`projects.html`、`writing.html`、`ci/README.md`；'
 '主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
 '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-294.md` | '
 '索引两页接上第 293 行（补记页一百四十三 → 一百四十四条、主索引份数句推到 Round 293 / 二百五十八份）；'
 '站点三页页脚月份从 `December 2026` 换成 `January 2027`，另十三页本来没有这一行，换词按正文记账、各短一字节；'
 '四份描述型台账分两支收口到 364,471，核对单补页脚换词与负增量记账两处；站点仓 `ci/README.md` 新建，将两层分工与三段结构写清；末者建档 | '
 'index-tail 80,091 → 82,707、主索引 101,098 → 102,298 · `0b05b5f`；map 77,217 → 77,908、now 21,799 → 21,934 · `63c8cee`；'
 'index 26,456 → 26,973 · `bcf4781`；projects 20,373 → 20,372、writing 29,554 → 29,553 · `7697eb5`；'
 'ci/README 新建 2,869 · `d4553d9`；四份台账 · `7923f5b` 与 `f109aa3`；round-294 新建 4,663 · `b33850b` |')

ROW_RM = ('| 294 | 2027-01-01 | [round-294.md](round-294.md) | '
 '索引两页接上第 293 行：补记页 80,091 → 82,707、主索引 101,098 → 102,298、份数句到二百五十八份（`0b05b5f`）；'
 '站点五页，map 77,217 → 77,908 与 Now 21,799 → 21,934（`63c8cee`）、首页 26,456 → 26,973（`bcf4781`）、'
 'projects 与 writing 的页脚换词各短一字节（`7697eb5`）；四份描述型台账与核对单收口到十六页合计 364,471（`7923f5b` / `f109aa3`）；'
 '站点仓 `ci/README.md` 新建 2,869（`d4553d9`）；建档 4,663（`b33850b`） |')

check('docs/rounds/index-tail.md', 82707)
check('docs/rounds/README.md', 102298)

lines = read('docs/rounds/index-tail.md').split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('| 293 |')]
assert len(idx) == 1, idx
lines.insert(idx[0] + 1, ROW_IT)
write('docs/rounds/index-tail.md', '\n'.join(lines))
check('docs/rounds/index-tail.md', 83859)

t = read('docs/rounds/README.md')
old = 'Round 36 到 Round 293，共二百五十八份'
assert t.count(old) == 1
t = t.replace(old, 'Round 36 到 Round 294，共二百五十九份')
lines = t.split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('| 293 | 2027-01-01 |')]
assert len(idx) == 1, idx
lines.insert(idx[0] + 1, ROW_RM)
write('docs/rounds/README.md', '\n'.join(lines))
check('docs/rounds/README.md', 102863)

commit(['docs/rounds/index-tail.md', 'docs/rounds/README.md'], 'docs: index rows to round 294, 259 files')
print('done')
