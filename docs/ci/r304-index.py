import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TAIL = '| 303 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-303.md` | 索引两页接上第 302 行（补记页表行一百五十二 → 一百五十三条、主索引份数句推到 Round 302 / 二百六十七份），「维护口径」这一轮未添；站点三页一笔：map 补第 302 行、到 86,175、表后句改到 302 并注明这一行是 R303 补的，Now 四卡换 299–302、台账句到 `round-302.md` / 一百五十三条 / 九万四千五百七十七字节 / 第 302 行、到 21,827，首页 `Latest` 补 R302 一段、到 31,117；四份描述型台账分两支收口到 377,053；末者建档。插行前多断言了一行邻行：补记页第 301 行之后是空行、`map.html` 之后是 `</table>`、`now.html` 那处的次行含 `class="round" href`，同页三处同名 `ul` 就此分清 | index-tail 93,240 → 94,577、主索引 107,815 → 108,950 · `6470827`；map 85,284 → 86,175、now 21,782 → 21,827、index 30,633 → 31,117 · `d0aec04`；核对单 38,573 → 39,436、短链总账 32,331 → 32,851 · `6162dbe`；阅读地图 72,749 → 73,479、导航审计 25,647 → 26,145 · `eda80ab`；round-303 新建 3,063 · `81d05b0` |\n'

ROW = '| 303 | 2027-01-01 | [round-303.md](round-303.md) | 索引两页接上第 302 行：补记页 93,240 → 94,577、主索引 107,815 → 108,950、份数句到二百六十七份（`6470827`）；站点三页一笔，map 接上第 302 行、到 86,175，now 四卡换 299–302、到 21,827，首页补 R302 一段、到 31,117（`d0aec04`），十六页合计 377,053；四份描述型台账分两支收口（`6162dbe` / `eda80ab`），建档 3,063（`81d05b0`）；第六节轮次表补第 302 行。插行前将邻行也断言了一次：`</table>`、空行、下一张卡的 `class="round" href`，三处插入一回就中。 |\n'

SENT = ' Round 303 用五笔数据将第 302 行接上、四份台账收口到 377,053，一条没红；三页里 map 长 891 字节、index 长 484、now 只长 45。这一轮的改法换了地方：插行前不只断言锚那一行，将它的下一行也一并断言——`</table>`、空行、下一张卡的行首；同页三处同名的 `<ul class="now">` 就此分清，判据在下一行，不在这一行本身。'

# ---- index-tail.md ----
p = os.path.join(ROOT, 'docs/rounds/index-tail.md')
s = open(p, encoding='utf-8').read()
lines = s.splitlines(True)
hit = [i for i, l in enumerate(lines) if l.startswith('| 302 | 站点 ')]
assert len(hit) == 1, hit
i = hit[0]
assert lines[i + 1].strip() == '', repr(lines[i + 1])
lines.insert(i + 1, TAIL)
s2 = ''.join(lines)

# ---- README.md ----
p2 = os.path.join(ROOT, 'docs/rounds/README.md')
t = open(p2, encoding='utf-8').read()
old = 'Round 36 到 Round 302，共二百六十七份'
assert t.count(old) == 1, t.count(old)
new = 'Round 36 到 Round 303，共二百六十八份'
t = t.replace(old, new)
tail_anchor = '左数其实是改后长度，会看着像回退。'
assert t.count(tail_anchor) == 1, t.count(tail_anchor)
t = t.replace(tail_anchor, tail_anchor + SENT)
tlines = t.splitlines(True)
hit2 = [j for j, l in enumerate(tlines) if l.startswith('| 302 | 2027-01-01 | [round-302.md]')]
assert len(hit2) == 1, hit2
j = hit2[0]
assert tlines[j + 1].strip() == '', repr(tlines[j + 1])
tlines.insert(j + 1, ROW)
t2 = ''.join(tlines)

print('index-tail', len(s.encode()), '->', len(s2.encode()))
print('README', len(open(p2, 'rb').read()), '->', len(t2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

open(p, 'w', encoding='utf-8').write(s2)
open(p2, 'w', encoding='utf-8').write(t2)
print('written')
