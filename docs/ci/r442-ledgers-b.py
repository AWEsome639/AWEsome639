#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R442 台账B支：阅读地图换时点与三页字节、导航审计续复算句、对账页补 R441 行。"""
import hashlib
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SA = ROOT / 'docs/rounds/sums-audit.md'

FINAL = {'pc': 199212, 'sl': 93648, 'rm': 135353, 'na': 96623, 'sa': 9081}

IN = {
    'rm': (134770, '83f032c319b4a01d275d2948fe4db3548609eeae'),
    'na': (96035, '6016857cf2e81bf9de2c071ee508d1caedae2388'),
    'sa': (9008, '548d582b9464352fca6788c97cd09dbc79883843'),
}
OUT = {'rm': 135353, 'na': 96623, 'sa': 9081}

RM_BULLET = ('Round 441 索引与站点各一笔（索引 `de7a442`、站点 `c85f8be`）：补记页 240,836 → 242,594、主索引 215,273 → 216,348，'
             '表体止于第 437 行、表行二百八十八条，份数句到四百零二份；站点三页到 195,367 / 21,765 / 92,067，'
             '`map.html` 表后句推到「第 436 行」并续链尾 68 字节，`now.html` 四卡换 440–437 且整页一字节未动；十六页 547,133（三页 309,199）。'
             '这一笔同时将五份描述型台账推到 R442 截面，其中核对单到 ' + '{:,}'.format(FINAL['pc']) +
             '、短链总账到 ' + '{:,}'.format(FINAL['sl']) + '，另三份随本页同笔换值。')

NA_TAIL = 'R441 复算 547,133（三页净涨 2,127：`map.html` 1,428、`now.html` 0、`index.html` 699）。'

NA_BULLET = ('Round 441 索引与站点两笔（索引 `de7a442`、站点 `c85f8be`）：`map.html` 接上第 435、436 两行（641 与 717 字节）到 195,367，'
             '`</table>` 随两行下移到第 614 行，表后句句首推到「第 436 行」，链尾续 62 字节；`now.html` 四张卡进 440 与 439 两张、'
             '退 436 与 435 两张，两两同宽，整页停在 21,765 不动；`index.html` 的 `Latest` 段续 R439 与 R440 两段共 699 字节到 92,067；'
             '十六页合计 545,006 → 547,133。')

SA_ROW = '| R441 | `c85f8be` | 92,067 | 195,367 | 21,765 | 547,133 | 547,133 | 0 |'


def load(path, key):
    t = path.read_text()
    size = len(t.encode())
    digest = hashlib.sha1(t.encode()).hexdigest()
    exp = IN[key]
    if size != exp[0] or digest != exp[1]:
        print('REFUSE %s %d %s' % (key, size, digest))
        sys.exit(1)
    return t


def save(path, text, key):
    size = len(text.encode())
    if size != OUT[key]:
        print('REFUSE OUT %s %d' % (key, size))
        sys.exit(1)
    path.write_text(text)
    print('WROTE %s %d %s' % (key, size, hashlib.sha1(text.encode()).hexdigest()))


def edit_rm():
    c = load(RM, 'rm').split(NL)
    assert len(c) == 547, len(c)
    assert c[4].startswith('表里的字节数是 2027-01-02 当轮（Round 439）'), c[4][:34]
    c[4] = c[4].replace('（Round 439）', '（Round 441）', 1)
    assert c[12].startswith('| 首页 | `index.html` | 91,368 | `d1619a8` |'), c[12][:40]
    c[12] = c[12].replace('91,368', '92,067', 1).replace('`d1619a8`', '`c85f8be`', 1)
    assert c[19].startswith('| Map | `map.html` | 193,939 | `d1619a8` |'), c[19][:40]
    c[19] = c[19].replace('193,939', '195,367', 1).replace('`d1619a8`', '`c85f8be`', 1)
    assert c[20].startswith('| Now | `now.html` | 21,765 | `d1619a8` |'), c[20][:40]
    c[20] = c[20].replace('`d1619a8`', '`c85f8be`', 1)
    assert c[50] == '| 主索引 | 同仓 `docs/rounds/README.md` | 215,273 字节 | 一轮一行，表体止于第 435 行 |', c[50]
    c[50] = '| 主索引 | 同仓 `docs/rounds/README.md` | 216,348 字节 | 一轮一行，表体止于第 437 行 |'
    assert c[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 240,836 字节，表行二百八十六条（含表头两行，数据 153–435'), c[51][:60]
    c[51] = c[51].replace('240,836', '242,594', 1).replace('二百八十六条', '二百八十八条', 1).replace('153–435', '153–437', 1)
    assert c[52].endswith('表体止于第 434 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |'), c[52][-30:]
    c[52] = c[52].replace('表体止于第 434 行', '表体止于第 436 行', 1)
    assert '（196,395 字节）' in c[54] and '（92,968 字节）' in c[54], c[54][-90:]
    c[54] = c[54].replace('（196,395 字节）', '（' + '{:,}'.format(FINAL['pc']) + ' 字节）', 1)
    c[54] = c[54].replace('（92,968 字节）', '（' + '{:,}'.format(FINAL['sl']) + ' 字节）', 1)
    assert c[542].startswith('Round 439 索引与站点各一笔（索引 `0f4428c`、站点 `d1619a8`）'), c[542][:30]
    assert c[543] == '', repr(c[543])
    out = NL.join(c[:543] + [RM_BULLET] + c[543:])
    save(RM, out, 'rm')


def edit_na():
    d = load(NA, 'na').split(NL)
    assert len(d) == 293, len(d)
    assert d[55].endswith('R439 复算 545,006（三页净涨 2,105：`map.html` 1,437、`now.html` −31、`index.html` 699）。'), d[55][-40:]
    d[55] = d[55] + NA_TAIL
    assert d[288].startswith('Round 439 索引与站点两笔（索引 `0f4428c`、站点 `d1619a8`）'), d[288][:30]
    assert d[289] == '', repr(d[289])
    out = NL.join(d[:289] + [NA_BULLET] + d[289:])
    save(NA, out, 'na')


def edit_sa():
    e = load(SA, 'sa').split(NL)
    assert len(e) == 127, len(e)
    assert e[98] == '| R439 | `d1619a8` | 91,368 | 193,939 | 21,765 | 545,006 | 545,006 | 0 |', e[98]
    assert e[99] == '', repr(e[99])
    out = NL.join(e[:99] + [SA_ROW] + e[99:])
    save(SA, out, 'sa')


def main():
    edit_rm()
    edit_na()
    edit_sa()
    print('DONE')


if __name__ == '__main__':
    main()
