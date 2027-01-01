import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TAIL = os.path.join(ROOT, 'docs/rounds/index-tail.md')
IDX = os.path.join(ROOT, 'docs/rounds/README.md')

ROW_304_TAIL = '| 304 | 站点 `map.html`'
ROW_305_TAIL = '| 305 | 站点 '
ROW_304_IDX = '| 304 | 2027-01-01 | [round-304.md](round-304.md) |'
ROW_305_IDX = '| 305 | 2027-01-01 | [round-305.md](round-305.md) |'

NEW_TAIL = (
    '| 305 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-305.md` | '
    '索引两页接上第 304 行（补记页表行一百五十四 → 一百五十五条、主索引份数句推到 Round 304 / 二百六十九份），'
    '「维护口径」这一轮未添；站点三页一笔：map 补第 304 行、到 88,076、表后句改到 304 并注明这一行是 R305 补的，'
    'Now 四卡换 301–304、台账句到 `round-304.md` / 一百五十五条 / 九万七千二百七十六字节 / 第 304 行、到 21,845，'
    '首页 `Latest` 补 R304 一段、到 32,217；四份描述型台账分两支收口到 380,072；末者建档。'
    '另有三处错落在核对单：补记页表行按公式自推错一位，一字之差补丁字节全等、只能 `grep` 读字验，'
    'now 反向瘦 33 字节不是回归 | '
    'index-tail 95,947 → 97,276、主索引 109,994 → 111,106 · `57ad4f2`；'
    'map 87,082 → 88,076、now 21,878 → 21,845、index 31,683 → 32,217 · `5db4f3f`；'
    '核对单 40,405 → 41,167、短链总账 33,371 → 33,953 · `e8bcf86`；'
    '阅读地图 74,189 → 75,043、导航审计 26,643 → 27,119 · `ee7ecde`；'
    'round-305 新建 3,136 · `5f2a030` |'
)

NEW_IDX_ROW = (
    '| 305 | 2027-01-01 | [round-305.md](round-305.md) | '
    '索引两页接上第 304 行：补记页 95,947 → 97,276、主索引 109,994 → 111,106、份数句到二百六十九份（`57ad4f2`）；'
    '站点三页一笔，map 接上第 304 行、到 88,076，now 四卡换 301–304、到 21,845，首页补 R304 一段、到 32,217'
    '（`5db4f3f`），十六页合计 380,072；四份描述型台账分两支收口（`e8bcf86` / `ee7ecde`），建档 3,136（`5f2a030`）；'
    '第六节轮次表补第 304 行。三处错写进核对单：表行数先读页面已有值、一字之差补丁字节可能全等、'
    'now 反向瘦身不是回归。 |'
)

COUNT_OLD = 'Round 36 到 Round 304，共二百六十九份'
COUNT_NEW = 'Round 36 到 Round 305，共二百七十份'

SEG_OLD = '与主载荷同一支 runner 连跑。'
SEG_NEW = (
    '与主载荷同一支 runner 连跑。 Round 305 用六笔数据将第 304 行接上、四份台账收口到 380,072，一条没红；'
    '三页里 map 长 994 字节、index 长 534、now 反而短了 33（新卡比挤掉的那张短）。'
    '三处错都落在核对单里：补记页表行按「行号减 149」自推错了一位，真值就在上一轮页面里写着；'
    '改法不是重推整支载荷，另写六百六十六字节的补丁只换那一处；'
    '一字之差时改前改后字节可能全等，`git ls-tree` 看不出，得 `git show` 读字；'
    '`now.html` 反向瘦身不是回归。'
)


def one(s, anchor):
    n = s.count(anchor)
    if n != 1:
        raise SystemExit('anchor %r hit %d' % (anchor, n))
    return s.index(anchor)


def do_tail():
    s = open(TAIL, encoding='utf-8').read()
    i = one(s, ROW_304_TAIL)
    j = s.index('\n', i)
    if s[j + 1:j + 2] != '\n':
        raise SystemExit('row 304 not followed by blank line')
    s = s[:j + 1] + NEW_TAIL + '\n' + s[j + 1:]
    if s.count(ROW_305_TAIL) != 1:
        raise SystemExit('row 305 count bad')
    return s


def do_idx():
    s = open(IDX, encoding='utf-8').read()
    one(s, COUNT_OLD)
    s = s.replace(COUNT_OLD, COUNT_NEW)
    one(s, SEG_OLD)
    s = s.replace(SEG_OLD, SEG_NEW)
    i = one(s, ROW_304_IDX)
    j = s.index('\n', i)
    if s[j + 1:j + 2] != '\n':
        raise SystemExit('idx table row 304 not followed by blank line')
    s = s[:j + 1] + NEW_IDX_ROW + '\n' + s[j + 1:]
    if s.count(ROW_305_IDX) != 1:
        raise SystemExit('idx row 305 count bad')
    return s


def main():
    tail = do_tail()
    idx = do_idx()
    if os.environ.get('DRY'):
        print(len(tail.encode('utf-8')), len(idx.encode('utf-8')))
        sys.exit(0)
    open(TAIL, 'w', encoding='utf-8').write(tail)
    open(IDX, 'w', encoding='utf-8').write(idx)
    print('ok')


main()
