#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R436 台账A支：核对单新起 Round 435 章、短链总账换时点句与三页字节。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

FINAL = {'pc': 189981, 'sl': 91707, 'rm': 133567, 'na': 94628, 'sa': 8862}
PREV_TOTAL = 513733

IN = {
    'pc': (186938, 'f24ffa93fc6e446810871e7676df4dd4ab61f2fd'),
    'sl': (91092, '647055e9534efee693c9051c2ca90c04f8238644'),
}
OUT = {
    'pc': (189981, '19580dd334ea6d0cfe4b642dcf0b86308b5dd8db'),
    'sl': (91707, 'f1f5bd82f7a21e3b7d7ffcba2e0d2bfde03fd231'),
}

PC_P1 = ('索引两页 `93ed894`（载荷 `9380eed`：`docs/ci/r435-index.py` 与 runner `.github/workflows/r435-index.yml` 同笔，'
         '`paths` 指 runner 自身路径）：`index-tail.md` 235,716 → 237,450（+1,734，318 → 320 行，'
         '接第 430、431 两行各 910 与 822 字节，加两个换行正好 1,734，表行二百七十九 → 二百八十一条、数据 153–431）；'
         '`rounds/README.md` 212,025 → 213,132（+1,107，539 → 541 行，两行各 579 与 526 字节，'
         '份数句等长换成「到 Round 430，共三百九十六份」，不占字节）。')
PC_P2 = ('站点三页 `149a4ab`（载荷 `17bedd7`，runner `.github/workflows/r435-site.yml` 与载荷同笔）：'
         '`map.html` 189,600 → 191,065（第 429、430 两行 678 与 717 字节＋两个换行，`</table>` 随两行下移到第 608 行，'
         '表后句句首「第 428 行」→「第 430 行」等宽不占字节，链尾那句从 82 字节接到 150、净加 68：678＋717＋2＋68＝1,465）；'
         '`now.html` 21,793 → 21,824（四张卡进 434 与 433 两张 465 与 510，退掉 430 与 429 两张 431 与 510、合计 941，'
         '卡片净加 34；台账句五处换字净减 3，整页 +31）；'
         '`index.html` 89,243 → 89,970（`Latest` 续 R433 与 R434 两段共 727 字节，'
         '末行两处 `round-432` 与一处「第 432 轮」等长换到 434，字节不动）。')
PC_P3 = ('另记三处：这一笔仍是索引与站点各一笔、末者建档，故两仓同一轮落地；`now.html` 这回又是「换卡几乎不涨」——'
         '卡片净加 34、台账句净减 3，整页只 +31，五处换字里档案名、份数、行号三处与原件字节全等，'
         '只有字节那句换了字、净减三字节，只看字节与 `ls-tree` 根本认不出台账句动过，得靠 `diff` 逐行认；'
         '`map.html` 的四枚 `</table>` 里大表那枚自带四空格缩进，表尾插入不能拿 `count` 定位，'
         '先打印下标、再断言它上面一行是 `<tr><td>428</td>`；'
         '份数三处各有出处——索引页「共三百九十六份」是表行口径（一笔 +2），`docs/rounds/` 实量 400 份，'
         '`now.html` 台账句写的是建档前份数 399，混着用就是假数。')
PC_P4 = ('结构数照旧现量：`map.html` 的 `<tr><td>` 仍 440 处（行首 316、六空格缩进 124），「表已排到第」仍只一处、'
         '落点由第 607 行到第 609 行，`<table` 与 `</table>` 各 4 枚，末个 `</table>` 由第 606 行下移到第 608 行；'
         '`now.html` 卡片仍四张，序为 434–431；十六页的页面数与短链处数这一轮一枚没动，仍是 267 / 232 / 171。')
PC_P5 = ('十六页合计按现量相加：538,570 → 540,793（三页 300,636 → 302,859，净涨 2,223：'
         '`map.html` 1,465、`now.html` 31、`index.html` 727；其余十三页一字未动）。'
         '五份描述型台账随本笔一起到 {total} 字节（核对单 {pc}、短链总账 {sl}、阅读地图 {rm}、导航审计 {na}、对账页 {sa}），'
         '比上一笔的 513,733 长出 {diff} 字节；这一笔仍是短链与核对单同支先落、其余三份另一支随后，两轮之间的账才对得上。')

SL_ROW_MAP = '| `map.html` | 191,065 | 24 | 22 |'
SL_ROW_NOW = '| `now.html` | 21,824 | 26 | 24 |'
SL_ROW_IDX = '| `index.html` | 89,970 | 19 | 18 |'
SL_BULLET = ('- Round 435 索引与站点两笔先后落地后合到 540,793（索引 `93ed894`、站点 `149a4ab`）：'
             '`map.html` 接上第 429、430 两行（678 与 717 字节）到 191,065，表后句句首推到「第 430 行」、'
             '链尾那句从 82 字节接到 150；'
             '`now.html` 四张卡进 434 与 433 两张（465 与 510），退掉 430 与 429 两张（431 与 510，合计 941），'
             '卡片净加 34、台账句五处换字净减 3、整页 +31 到 21,824；'
             '`index.html` 的 `Latest` 段续 R433 与 R434 两段共 727 字节到 89,970；'
             '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。')


def edit_pc(lines, s):
    total = sum(s.values())
    p5 = PC_P5.format(total=format(total, ','), pc=format(s['pc'], ','), sl=format(s['sl'], ','),
                      rm=format(s['rm'], ','), na=format(s['na'], ','), sa=format(s['sa'], ','),
                      diff=format(total - PREV_TOTAL, ','))
    new = ['### Round 435', '', PC_P1, '', PC_P2, '', PC_P3, '', PC_P4, '', p5]
    assert lines[993].startswith('十六页合计按现量相加：536,282 → 538,570'), lines[993][:40]
    assert lines[983] == '### Round 433', lines[983]
    assert lines[994] == '', repr(lines[994])
    return NL.join(lines[:994] + [''] + new + lines[994:])


def edit_sl(lines, s):
    assert lines[2].startswith('时点：Round 433（2027-01-02）。'), lines[2][:40]
    assert lines[10] == '| `map.html` | 189,600 | 24 | 22 |', lines[10]
    assert lines[13] == '| `now.html` | 21,793 | 26 | 24 |', lines[13]
    assert lines[15] == '| `index.html` | 89,243 | 19 | 18 |', lines[15]
    assert lines[309].startswith('- Round 433 索引与站点两笔先后落地后合到 538,570'), lines[309][:40]
    out = lines[:]
    out[2] = out[2].replace('Round 433', 'Round 435').replace('538,570 字节', '540,793 字节')
    out[10] = SL_ROW_MAP
    out[13] = SL_ROW_NOW
    out[15] = SL_ROW_IDX
    return NL.join(out[:310] + [SL_BULLET] + out[310:])


def main() -> int:
    dry = os.environ.get('DRY') == '1'
    raw = {}
    for key in ('pc', 'sl'):
        b = {'pc': PC, 'sl': SL}[key].read_bytes()
        raw[key] = b
        print('改前 %s：%d 字节 %s' % (key, len(b), hashlib.sha1(b).hexdigest()))
        assert (len(b), hashlib.sha1(b).hexdigest()) == IN[key], (key, len(b), hashlib.sha1(b).hexdigest())
    out = {
        'pc': edit_pc(raw['pc'].decode().split(NL), FINAL),
        'sl': edit_sl(raw['sl'].decode().split(NL), FINAL),
    }
    for k in ('pc', 'sl'):
        b = out[k].encode()
        print('终值 %s：%d 字节 %s' % (k, len(b), hashlib.sha1(b).hexdigest()))
        assert (len(b), hashlib.sha1(b).hexdigest()) == OUT[k], (k, len(b), hashlib.sha1(b).hexdigest())
        assert b.endswith(NL.encode()), k
    if dry:
        print('DRY：不落盘')
        return 0
    PC.write_text(out['pc'], encoding='utf-8')
    SL.write_text(out['sl'], encoding='utf-8')
    print('已落盘两份')
    return 0


if __name__ == '__main__':
    sys.exit(main())
