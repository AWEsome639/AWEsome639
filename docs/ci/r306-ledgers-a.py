import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHECKS = os.path.join(ROOT, 'docs/publish-checks.md')
LINKS = os.path.join(ROOT, 'docs/shortlink-inventory.md')

CHECKS_TAIL = '字节相等不等于没改，也不等于改对了。'
CHECKS_ADD = (
    '\n\n**断言切片要够长，且「判据在下一行」不是处处适用。** Round 306 的站点载荷里两处被自己绞住：'
    '`map.html` 插行前要断言锚的下一行是 `    </table>`，切片写成 `s[j + 1:j + 9]`，只有八字节，'
    '读回来是 `    </ta`，与整串比必不等——改成对够长的切片取 `startswith` 才稳。'
    '另一处是卡片：`<b>Round N</b>` 与 `<li><a class="round" ...>` 同在一行，'
    '若按上一轮那套「判据在下一行」去读，读到的是下一张卡；同一页里两套结构并存，判据得按结构分别定。'
    '还有一处不算错、但值得记：`now.html` 的台账句与新卡片都写 `round-305.md`，全页计数是二不是一，'
    '断言的数要按「页面里本来就有几处」来定，不能一律要求 `count == 1`。'
)

LINK_TIME_OLD = '时点：Round 305（2027-01-01）。'
LINK_TIME_NEW = '时点：Round 306（2027-01-01）。'
LINK_SUM_OLD = '页面合计 380,072 字节。'
LINK_SUM_NEW = '页面合计 381,561 字节。'

ROW_MAP_OLD = '| `map.html` | 88,076 | 24 | 22 |'
ROW_MAP_NEW = '| `map.html` | 89,012 | 24 | 22 |'
ROW_NOW_OLD = '| `now.html` | 21,845 | 26 | 24 |'
ROW_NOW_NEW = '| `now.html` | 21,807 | 26 | 24 |'
ROW_IDX_OLD = '| `index.html` | 32,217 | 19 | 18 |'
ROW_IDX_NEW = '| `index.html` | 32,808 | 19 | 18 |'

LAST_BULLET = '三页合计 378,577 → 380,072（+1,495）。短链仍二百六十七处，这一轮一张未增。'
NEW_BULLET = (
    '\n- Round 306 换数到 R306：`map.html` 接上第 305 行、表后句改到第 305 行并注明这一行是 R306 补的、'
    '到 89,012（长 936 字节）；`now.html` 的四张卡从 301–304 换到 302–305，并顺手将 303 与 304 两行的次序摆正，'
    '台账句推到 `round-305.md` / 二百七十份 / 一百五十六条 / 98,618 字节、到 21,807'
    '（短 38 字节——新卡比挤掉的 301 那行短）；`index.html` 的 `Latest` 补 R305 一段、末句改指 `round-305`、'
    '到 32,808；三页合计 380,072 → 381,561（+1,489）。短链仍二百六十七处，这一轮一张未增。'
)


def one(s, anchor):
    n = s.count(anchor)
    if n != 1:
        raise SystemExit('anchor %r hit %d' % (anchor, n))
    return s.index(anchor)


def do_checks():
    s = open(CHECKS, encoding='utf-8').read()
    if not s.endswith(CHECKS_TAIL + '\n'):
        raise SystemExit('checks tail unexpected: %r' % s[-40:])
    s = s.rstrip('\n') + CHECKS_ADD + '\n'
    if 'Round 306 的站点载荷' not in s:
        raise SystemExit('checks add missing')
    return s


def do_links():
    s = open(LINKS, encoding='utf-8').read()
    for old, new in (
        (LINK_TIME_OLD, LINK_TIME_NEW),
        (LINK_SUM_OLD, LINK_SUM_NEW),
        (ROW_MAP_OLD, ROW_MAP_NEW),
        (ROW_NOW_OLD, ROW_NOW_NEW),
        (ROW_IDX_OLD, ROW_IDX_NEW),
    ):
        one(s, old)
        s = s.replace(old, new)
    one(s, LAST_BULLET)
    s = s.replace(LAST_BULLET, LAST_BULLET + NEW_BULLET)
    if s.count('Round 306 换数到 R306') != 1:
        raise SystemExit('bullet count bad')
    return s


def main():
    c = do_checks()
    l = do_links()
    if os.environ.get('DRY'):
        print(len(c.encode('utf-8')), len(l.encode('utf-8')))
        sys.exit(0)
    open(CHECKS, 'w', encoding='utf-8').write(c)
    open(LINKS, 'w', encoding='utf-8').write(l)
    print('ok')


main()
