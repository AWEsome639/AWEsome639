import os, sys, pathlib, subprocess

def die(m):
    print('FAIL ' + m)
    sys.exit(1)

ROW = ('| 299 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 '
       '`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、'
       '`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、'
       '`docs/rounds/round-299.md` | 索引两页接上第 298 行（补记页表行一百四十九 → 一百五十条、'
       '主索引份数句推到 Round 298 / 二百六十三份），主索引句尾添一句「干跑分两种情形、抄锚别从 repr 取」；'
       '站点三页一笔：map 补第 298 行、表后句改到 298 并注明补行轮次，Now 四卡换 295–298、'
       '台账句到 `round-298.md`、一百四十九行、八万九千零三十一字节，首页 `Latest` 补 R298 一段；'
       '四份描述型台账分两支收口到 371,627；末者建档 | '
       'index-tail 87,839 → 89,031、主索引 104,658 → 105,421 · `580e3f4`；'
       'map 81,837 → 82,655、now 21,952 → 21,864、index 28,780 → 29,174 · `ec1c4ee`；'
       '核对单 33,751 → 35,414、短链总账 29,994 → 30,600 · `3aa2112`；'
       '阅读地图 70,080 → 70,596、导航审计 23,687 → 24,139 · `6fd1634`；'
       'round-299 新建 3,303 · `8d73685` |')

p = pathlib.Path('docs/rounds/index-tail.md')
s = p.read_text(encoding='utf-8')
L = s.split('\n')
hit = [i for i, l in enumerate(L) if l.startswith('| 298 | 站点 ')]
if len(hit) != 1:
    die('index-tail anchor 298 hit=%r' % hit)
k = hit[0]
if L[k + 1] != '':
    die('index-tail next line not blank: %r' % L[k + 1][:40])
if '| 299 |' in s:
    die('index-tail already has row 299')
L.insert(k + 1, ROW)
s = '\n'.join(L)

old = '- 一刻钟里的次序、四份台账为何分两支、怎么判提交真落地，写在 `docs/rounds/how-a-round-works.md`；那页不记数字，只记顺序与判据。'
if s.count(old) != 1:
    die('index-tail method bullet count=%d' % s.count(old))
new = old + '\n- 三百轮的份数、页面与几条判据收在一页里，`docs/rounds/three-hundred.md`；那页只做截面，不替各轮档案记事。'
s = s.replace(old, new)
p.write_text(s, encoding='utf-8')

q = pathlib.Path('docs/rounds/README.md')
r = q.read_text(encoding='utf-8')
line_old = 'Round 36 到 Round 298，共二百六十三份，'
if r.count(line_old) != 1:
    die('README count sentence count=%d' % r.count(line_old))
r = r.replace(line_old, 'Round 36 到 Round 299，共二百六十四份，')
tail = '另记一个抄锚的坑：从 `repr()` 读会多带一个引号，照抄必不中。'
if r.count(tail) != 1:
    die('README tail sentence count=%d' % r.count(tail))
r = r.replace(tail, tail + ' Round 299 用五笔数据把第 298 行接上、四份台账收口到 371,627，一条没红；Round 300 另开一页 `three-hundred.md`，将三百轮的份数、页面与判据收在一处。')

anchor = '| 298 | 2027-01-01 | [round-298.md](round-298.md) |'
hit2 = [i for i, l in enumerate(r.split('\n')) if l.startswith(anchor)]
if len(hit2) != 1:
    die('README row 298 hit=%r' % hit2)
R300 = ('| 299 | 2027-01-01 | [round-299.md](round-299.md) | 索引两页接上第 298 行：'
        '补记页 87,839 → 89,031、主索引 104,658 → 105,421、份数句到二百六十三份（`580e3f4`）；'
        '站点三页一笔，map 接上第 298 行、到 82,655，now 四卡换 295–298、到 21,864，'
        '首页补 R298 一段、到 29,174（`ec1c4ee`），十六页合计 371,627；'
        '四份描述型台账分两支收口（`3aa2112` / `6fd1634`），建档 3,303（`8d73685`）；'
        '第六节轮次表补第 298 行。 |')
lines = r.split('\n')
lines.insert(hit2[0] + 1, R300)
r = '\n'.join(lines)
if '| 299 | 2027-01-01' in '\n'.join(lines[:hit2[0] + 1]):
    die('README row 299 duplicated above anchor')
q.write_text(r, encoding='utf-8')

print('index-tail %d' % len(s.encode('utf-8')))
print('README %d' % len(r.encode('utf-8')))

if os.environ.get('DRY'):
    sys.exit(0)

subprocess.check_call(['git', 'add', 'docs/rounds/index-tail.md', 'docs/rounds/README.md'])
subprocess.check_call(['git', 'commit', '-q', '-m', 'docs: index two pages to round 299'])
subprocess.check_call(['git', 'push', '-q', 'origin', 'main'])
print('pushed')
