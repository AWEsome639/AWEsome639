import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
dry = os.environ.get('DRY')

ROW_T = "| 306 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-306.md` | 索引两页接上第 305 行（补记页表行一百五十五 → 一百五十六条、主索引份数句推到 Round 305 / 二百七十份），「维护口径」这一轮未添；站点三页一笔：map 补第 305 行、到 89,012、表后句改到 305 并注明这一行是 R306 补的，now 四卡换 302–305 并将 303 与 304 两行的次序摆正、台账句到 `round-305.md` / 一百五十六条 / 九万八千六百一十八字节 / 第 305 行、到 21,807，首页 `Latest` 补 R305 一段、到 32,808；四份描述型台账分两支收口到 381,561；末者建档。另有三处错落在核对单：断言切片只有八字节、读回 `    </ta` 与整串比必不等，「判据在下一行」不是处处适用，now 页内 `round-305.md` 本就是两处、计数不能一律要求为一 | index-tail 97,276 → 98,618、主索引 111,106 → 112,287 · `1d3b9f7`；map 88,076 → 89,012、now 21,845 → 21,807、index 32,217 → 32,808 · `0aab5ae`；核对单 41,167 → 41,967、短链总账 33,953 → 34,557 · `51f0433`；阅读地图 75,043 → 75,871、导航审计 27,119 → 27,716 · `03d50c0`；round-306 新建 2,828 · `eec8dc6` |"

ROW_M = "| 306 | 2027-01-01 | [round-306.md](round-306.md) | 索引两页接上第 305 行：补记页 97,276 → 98,618、主索引 111,106 → 112,287、份数句到二百七十份（`1d3b9f7`）；站点三页一笔，map 接上第 305 行、到 89,012，now 四卡换 302–305、到 21,807，首页补 R305 一段、到 32,808（`0aab5ae`），十六页合计 381,561；四份描述型台账分两支收口（`51f0433` / `03d50c0`），建档 2,828（`eec8dc6`）；第六节轮次表补第 305 行。三处错写进核对单：断言切片要够长、判据按结构分别定、计数不能一律要求为一。 |"

TAIL = " Round 306 用五笔数据将第 305 行接上、四份台账收口到 381,561，一条没红；三页里 map 长 936 字节、index 长 591、now 反而短了 38（新卡比挤掉的那张短，连着两轮变短，不是回归）。三处错都不在「数」上，而在断言的形状：插行前要断言锚的下一行是 `</table>`，切片只取了八字节、读回 `    </ta` 与整串比必不等，改成对够长切片取 `startswith`；`<b>Round N</b>` 与 `<li>` 同在一行，「判据在下一行」不是处处适用；`now.html` 的台账句与新卡片都写 `round-305.md`，页内本就是两处，断言的数要按页面里本来有几处来定。"

def fix(path, fn):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    t = fn(s)
    if dry:
        print(path, len(t.encode()))
        return None
    open(p, 'w', encoding='utf-8').write(t)
    return t

def tail(s):
    old = '| 305 | 站点 `'
    assert s.count(old) == 1
    i = s.index(old)
    j = s.index('\n', i)
    k = s.index('\n', j + 1)
    assert s[j + 1:k] == ''
    assert s[k + 1:k + 17].startswith('> 订正（Round 284）')
    return s[:j + 1] + ROW_T + '\n' + s[j + 1:]

def main_idx(s):
    assert s.count('Round 36 到 Round 305，共二百七十份') == 1
    s = s.replace('Round 36 到 Round 305，共二百七十份',
                  'Round 36 到 Round 306，共二百七十一份')
    assert s.count('`now.html` 反向瘦身不是回归。') == 1
    s = s.replace('`now.html` 反向瘦身不是回归。',
                  '`now.html` 反向瘦身不是回归。' + TAIL)
    old = '| 305 | 2027-01-01 | [round-305.md](round-305.md) |'
    assert s.count(old) == 1
    i = s.index(old)
    j = s.index('\n', i)
    k = s.index('\n', j + 1)
    assert s[j + 1:k] == ''
    assert s[k + 1:k + 28].startswith('<p align="center"><img')
    return s[:j + 1] + ROW_M + '\n' + s[j + 1:]

fix('docs/rounds/index-tail.md', tail)
fix('docs/rounds/README.md', main_idx)
if dry:
    sys.exit(0)
print('done')
