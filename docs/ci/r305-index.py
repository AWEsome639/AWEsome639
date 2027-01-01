import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

TAIL = '| 304 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-304.md` | 索引两页接上第 303 行（补记页表行一百五十三 → 一百五十四条、主索引份数句推到 Round 303 / 二百六十八份），「维护口径」这一轮未添；站点三页一笔：map 补第 303 行、到 87,082、表后句改到 303 并注明这一行是 R304 补的，Now 四卡换 300–303、台账句到 `round-303.md` / 一百五十四条 / 九万五千九百四十七字节 / 第 303 行、到 21,878，首页 `Latest` 补 R303 一段、到 31,683；四份描述型台账分两支收口到 378,577；末者建档。另有两处错落在核对单：载荷回执比本地少三字节（全角空格被键入通道留成半角）、表后句里先写的估数按实测改了 | index-tail 94,577 → 95,947、主索引 108,950 → 109,994 · `e1b6771`；map 86,175 → 87,082、now 21,827 → 21,878、index 31,117 → 31,683 · `5d896f4`；核对单 39,436 → 40,405、短链总账 32,851 → 33,371 · `2e73145`；阅读地图 73,479 → 74,189、导航审计 26,145 → 26,643 · `0455f6b`；round-304 新建 2,901 · `a27ebd9` |'

ROWT = '| 304 | 2027-01-01 | [round-304.md](round-304.md) | 索引两页接上第 303 行：补记页 94,577 → 95,947、主索引 108,950 → 109,994、份数句到二百六十八份（`e1b6771`）；站点三页一笔，map 接上第 303 行、到 87,082，now 四卡换 300–303、到 21,878，首页补 R303 一段、到 31,683（`5d896f4`），十六页合计 378,577；四份描述型台账分两支收口（`2e73145` / `0455f6b`），建档 2,901（`a27ebd9`）；第六节轮次表补第 303 行。两处错写进核对单：载荷字节与本地不等先 `cmp`、一句话里的估数按落库实测改。 |'

EXP = ' Round 304 用五笔数据将第 303 行接上、四份台账收口到 378,577，一条没红；三页里 map 长 907 字节、index 长 566、now 只长 51。两处错都在载荷上：站点载荷回执比本地少三字节，差的是一枚全角空格，键入通道把它留成了半角，后来改写成 `\\u3000` 转义；表后句里先按上一轮长短写了估数「45 字节」，真数 51，另推一支四百零一字节的补丁只换那一短句，与主载荷同一支 runner 连跑。'


def ins(lines, anchor, new, nxt=None):
    idx = [i for i, l in enumerate(lines) if l.startswith(anchor)]
    assert len(idx) == 1, (anchor, len(idx))
    i = idx[0]
    if nxt is not None:
        assert lines[i + 1] == nxt, (anchor, repr(lines[i + 1]))
    lines.insert(i + 1, new)
    return lines


def rep(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)


# index-tail
p = os.path.join(ROOT, 'docs/rounds/index-tail.md')
s = open(p, encoding='utf-8').read()
L = s.split('\n')
L = ins(L, '| 303 | 站点 ', TAIL, '')
s2 = '\n'.join(L)

# rounds/README
p2 = os.path.join(ROOT, 'docs/rounds/README.md')
r = open(p2, encoding='utf-8').read()
r2 = rep(r, 'Round 36 到 Round 303，共二百六十八份', 'Round 36 到 Round 304，共二百六十九份')
r2 = rep(r2, '判据在下一行，不在这一行本身。', '判据在下一行，不在这一行本身。' + EXP)
L2 = r2.split('\n')
L2 = ins(L2, '| 303 | 2027-01-01 | [round-303.md](round-303.md) |', ROWT, '')
r2 = '\n'.join(L2)

if os.environ.get('DRY'):
    print('index-tail', len(s.encode()), '->', len(s2.encode()))
    print('README', len(r.encode()), '->', len(r2.encode()))
    sys.exit(0)

open(p, 'w', encoding='utf-8').write(s2)
open(p2, 'w', encoding='utf-8').write(r2)
print('done')
