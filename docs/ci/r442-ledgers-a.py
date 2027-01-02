#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R442 台账A支：核对单新起 Round 441 章、短链总账换时点句与三页字节。"""
import hashlib
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

FINAL = {'pc': 199212, 'sl': 93648, 'rm': 135353, 'na': 96623, 'sa': 9081}
PREV_TOTAL = 529176

IN = {
    'pc': (196395, '4cd944082e3e22336c921c9b9d7a15b8e74e43ea'),
    'sl': (92968, '541fc0d82e609166bc4e723a0349115247d78490'),
}
OUT = {
    'pc': 199212,
    'sl': 93648,
}

CHAPTER = [
    '### Round 441',
    '',
    '索引两页 `de7a442`（载荷 `96fb638`：`docs/ci/r441-index.py` 与 runner `.github/workflows/r441-index.yml` 同笔，`paths` 指 runner 自身路径）：`docs/rounds/index-tail.md` 240,836 → 242,594（+1,758，324 → 326 元素，接第 436、437 两行各 850 与 906 字节、两枚换行共 2 字节）；`docs/rounds/README.md` 215,273 → 216,348（+1,075，表体补 544 与 523 两行、两枚换行 2 字节，另份数句那行 40,683 → 40,689 多六字节，「共四百份」换「共四百零二份」）。',
    '',
    '站点三页 `c85f8be`（载荷 `394dc3a`，runner `.github/workflows/r441-site.yml` 与载荷同笔）：`map.html` 193,939 → 195,367（第 435、436 两行 641 与 717 字节、两枚换行 2 字节，表后句与链尾那一行 5,942 → 6,010 净涨 68，四者相加 1,428）；`now.html` 21,765 → 21,765，净 0：四张卡进 440 与 439 两张（465 与 482），退掉 436 与 435 两张（465 与 482），台账句 406 字节一字未增，进出两两相等，改前改后同字节；`index.html` 91,368 → 92,067（+699，`Latest` 段那一行 73,745 → 74,444，尾部「第 438 轮」那行 133 字节等宽换 440）。',
    '',
    '另记三处：一是 `now.html` 这一轮的净 0 不是漏笔，进的两张与退的两张字节恰好两两相等，`git ls-tree` 与 `cat-file -s` 全看不出变化，只有 `git show` 的四行一进一出能认，往后核这一页得读字不读字节；二是 `index.html` 这轮的 +699 与 R439 分毫不差、`map.html` 的 1,428 与 R439 的 1,437 只差九字节，同一条算式走第二遍时增量本身完全不能互证，能证的仍是 sha1 与 `diff`；三是两仓两支载荷分仓分笔，各挂自己的 runner，谁先落库都不影响另一支的常量，落库后两支产物都与 scratch 稿逐字全等。',
    '',
    '结构数照旧现量：`map.html` 的 `<tr><td>` 446 → 448（行首 322 → 324、六空格缩进 124 未变），「表已排到第」仍只一处、落点由第 613 行到第 615 行，`<table` 与 `</table>` 各 4 枚，末个 `</table>` 由第 612 行下移到第 614 行；`now.html` 卡片仍四张，序为 440–437，元素数 227 未变；`index.html` 元素数 328 未变；十六页的页面数与短链处数这一轮一枚没动，仍是 267 / 232 / 171。',
    '',
    '十六页合计按现量相加：545,006 → 547,133（三页 307,072 → 309,199，净涨 2,127：`map.html` 1,428、`now.html` 0、`index.html` 699；其余十三页一字未动）。五份描述型台账随本笔一起到 533,917 字节（核对单 199,212、短链总账 93,648、阅读地图 135,353、导航审计 96,623、对账页 9,081），比上一笔的 529,176 长出 4,741 字节；这一笔仍是短链与核对单同支先落、其余三份另一支随后，两轮之间的账才对得上。',
]

SL_TIME = '时点：Round 441（2027-01-02）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 547,133 字节（Round 320 起账面高记的六十六字节、Round 325 少记的一千，已在 Round 326 按逐页现量一并订正，此后只认现量）。'
SL_MAP = '| `map.html` | 195,367 | 24 | 22 |'
SL_INDEX = '| `index.html` | 92,067 | 19 | 18 |'
SL_BULLET = '- Round 441 索引与站点两笔先后落地后合到 547,133（索引 `de7a442`、站点 `c85f8be`）：`map.html` 接上第 435、436 两行（641 与 717 字节）到 195,367，表后句句首推到「第 436 行」、链尾多续 62 字节，那一行整行 5,942 → 6,010；`now.html` 四张卡进 440 与 439 两张（465 与 482）又退掉 436 与 435 两张（465 与 482），进出的字节正好两两相等，卡片、台账句、整页都停在 21,765 不动；`index.html` 的 `Latest` 段一行 73,745 长到 74,444 共 699 字节，尾部「第 438 轮」那行等宽换成 440；处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。'


def check(path, key):
    t = path.read_text()
    size = len(t.encode())
    digest = hashlib.sha1(t.encode()).hexdigest()
    exp_size, exp_digest = IN[key]
    if size != exp_size or digest != exp_digest:
        print('REFUSE %s %d %s' % (key, size, digest))
        sys.exit(1)
    return t


def write(path, text, key):
    size = len(text.encode())
    if size != OUT[key]:
        print('REFUSE OUT %s %d' % (key, size))
        sys.exit(1)
    path.write_text(text)
    print('WROTE %s %d %s' % (key, size, hashlib.sha1(text.encode()).hexdigest()))


def edit_pc():
    t = check(PC, 'pc')
    a = t.split(NL)
    assert len(a) == 1032, len(a)
    assert a[1019] == '### Round 439', a[1019]
    assert a[1029].startswith('十六页合计按现量相加：542,901 → 545,006'), a[1029][:40]
    assert a[1030] == '' and a[1031] == '', (a[1030], a[1031])
    out = NL.join(a[:1030] + [''] + CHAPTER + a[1030:])
    tail = CHAPTER[-1]
    assert '{:,}'.format(FINAL['pc']) in tail
    assert '{:,}'.format(FINAL['sl']) in tail
    assert '{:,}'.format(sum(FINAL.values())) in tail
    write(PC, out, 'pc')


def edit_sl():
    t = check(SL, 'sl')
    b = t.split(NL)
    assert len(b) == 316, len(b)
    assert b[2].startswith('时点：Round 439（2027-01-02）'), b[2][:24]
    assert b[10] == '| `map.html` | 193,939 | 24 | 22 |', b[10]
    assert b[13] == '| `now.html` | 21,765 | 26 | 24 |', b[13]
    assert b[15] == '| `index.html` | 91,368 | 19 | 18 |', b[15]
    assert b[312].startswith('- Round 439 索引与站点两笔先后落地后合到 545,006'), b[312][:30]
    assert b[313] == '' and b[314] == ''
    b[2] = SL_TIME
    b[10] = SL_MAP
    b[15] = SL_INDEX
    out = NL.join(b[:313] + [SL_BULLET] + b[313:])
    write(SL, out, 'sl')


def main():
    edit_pc()
    edit_sl()
    print('DONE')


if __name__ == '__main__':
    main()
