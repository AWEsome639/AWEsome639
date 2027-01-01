import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAP_ = os.path.join(ROOT, 'docs/reading-map.md')
NAV = os.path.join(ROOT, 'docs/site-nav-audit.md')

RM_TIME_OLD = '当轮（Round 305）的 `wc -c` 实测值'
RM_TIME_NEW = '当轮（Round 306）的 `wc -c` 实测值'

RM_IDX_OLD = '| 首页 | `index.html` | 32,217 | `5db4f3f` |'
RM_IDX_NEW = '| 首页 | `index.html` | 32,808 | `0aab5ae` |'
RM_MAP_OLD = '| Map | `map.html` | 88,076 | `5db4f3f` |'
RM_MAP_NEW = '| Map | `map.html` | 89,012 | `0aab5ae` |'
RM_NOW_OLD = '| Now | `now.html` | 21,845 | `5db4f3f` |'
RM_NOW_NEW = '| Now | `now.html` | 21,807 | `0aab5ae` |'

RM_MAIN_OLD = '| 主索引 | 同仓 `docs/rounds/README.md` | 111,106 字节 | 一轮一行，表体止于第 304 行 |'
RM_MAIN_NEW = '| 主索引 | 同仓 `docs/rounds/README.md` | 112,287 字节 | 一轮一行，表体止于第 305 行 |'
RM_TAIL_OLD = '| 补记 | 同仓 `docs/rounds/index-tail.md` | 97,276 字节，表行一百五十五条（含表头两行，数据 153–304'
RM_TAIL_NEW = '| 补记 | 同仓 `docs/rounds/index-tail.md` | 98,618 字节，表行一百五十六条（含表头两行，数据 153–305'

RM_SEG_OLD = '导航审计 26,643 → 27,119。'
RM_SEG_NEW = (
    '导航审计 26,643 → 27,119。'
    '\n\nRound 306 换的是「断言」的形状，不是数：`map.html` 插行前要断言锚的下一行是 `    </table>`，'
    '切片写成 `s[j + 1:j + 9]`，只有八字节，读回来是 `    </ta`，与整串比必不等；'
    '改成对够长的切片取 `startswith` 才稳。卡片那边则是反过来的——`<b>Round N</b>` 与 `<li>` 同在一行，'
    '按上一轮的「判据在下一行」去读，读到的是下一张卡。同一页里两套结构并存，判据得按结构分别定。'
    '另有一处不算错：`now.html` 的台账句与新卡片都写 `round-305.md`，全页计数是二不是一，'
    '断言的数要按页面里本来就有几处来定。'
    '\n\n四份描述型台账这一轮一并收口到 381,561：核对单 41,167 → 41,967、短链总账 33,953 → 34,557（`51f0433`）、'
    '本页与导航审计随之换数。'
)

NAV_IDX_OLD = '| `index.html` | 32,217 | 16 | — |'
NAV_IDX_NEW = '| `index.html` | 32,808 | 16 | — |'
NAV_MAP_OLD = '| `map.html` | 88,076 | 12 |'
NAV_MAP_NEW = '| `map.html` | 89,012 | 12 |'
NAV_NOW_OLD = '| `now.html` | 21,845 | 11 |'
NAV_NOW_NEW = '| `now.html` | 21,807 | 11 |'

NAV_NOTE_OLD = 'R304 补第 303 行，R305 补第 304 行） |'
NAV_NOTE_NEW = 'R304 补第 303 行，R305 补第 304 行，R306 补第 305 行） |'

NAV_SUM_OLD = 'R304 复算 378,577，R305 复算 380,072。'
NAV_SUM_NEW = 'R304 复算 378,577，R305 复算 380,072，R306 复算 381,561。'

NAV_LAST = '三页合计 378,577 → 380,072（+1,495）。'
NAV_ADD = (
    '\n- R306（2027-01-01）：`map.html` 轮次表接上第 305 行、到 89,012（长 936 字节），'
    '`now.html` 的四张卡从 301–304 换到 302–305、并顺手将 303 与 304 两行的次序摆正、到 21,807'
    '（这回短 38 字节——新卡比挤掉的 301 那行短，台账句同时换到 `round-305.md` / 二百七十份 / '
    '一百五十六条 / 98,618 字节、第 305 行），`index.html` 的 `Latest` 补 R305 一段、到 32,808；'
    '三页合计 380,072 → 381,561（+1,489）。本表十六行的字节跟着换，nav 条数一处未动。'
)


def one(s, anchor):
    n = s.count(anchor)
    if n != 1:
        raise SystemExit('anchor %r hit %d' % (anchor, n))
    return s.index(anchor)


def do_rm():
    s = open(MAP_, encoding='utf-8').read()
    for old, new in (
        (RM_TIME_OLD, RM_TIME_NEW),
        (RM_IDX_OLD, RM_IDX_NEW),
        (RM_MAP_OLD, RM_MAP_NEW),
        (RM_NOW_OLD, RM_NOW_NEW),
        (RM_MAIN_OLD, RM_MAIN_NEW),
        (RM_TAIL_OLD, RM_TAIL_NEW),
    ):
        one(s, old)
        s = s.replace(old, new)
    one(s, RM_SEG_OLD)
    s = s.replace(RM_SEG_OLD, RM_SEG_NEW)
    if s.count('Round 306 换的是') != 1:
        raise SystemExit('rm seg count bad')
    return s


def do_nav():
    s = open(NAV, encoding='utf-8').read()
    for old, new in (
        (NAV_IDX_OLD, NAV_IDX_NEW),
        (NAV_MAP_OLD, NAV_MAP_NEW),
        (NAV_NOW_OLD, NAV_NOW_NEW),
        (NAV_NOTE_OLD, NAV_NOTE_NEW),
        (NAV_SUM_OLD, NAV_SUM_NEW),
    ):
        one(s, old)
        s = s.replace(old, new)
    one(s, NAV_LAST)
    s = s.replace(NAV_LAST, NAV_LAST + NAV_ADD)
    if s.count('R306（2027-01-01）') != 1:
        raise SystemExit('nav bullet count bad')
    return s


def main():
    r = do_rm()
    n = do_nav()
    if os.environ.get('DRY'):
        print(len(r.encode('utf-8')), len(n.encode('utf-8')))
        sys.exit(0)
    open(MAP_, 'w', encoding='utf-8').write(r)
    open(NAV, 'w', encoding='utf-8').write(n)
    print('ok')


main()
