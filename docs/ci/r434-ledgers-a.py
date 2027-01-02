#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R434 台账A支：核对单新起 Round 433 章、短链总账换时点句与三页字节。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

FINAL = {'pc': 186938, 'sl': 91092, 'rm': 132971, 'na': 93943, 'sa': 8789}
PREV_TOTAL = 508510

IN = {
    'pc': (183694, '0c91d210106f6c90c3ac0ab961b4479bdf339789'),
    'sl': (90456, '91926154846b9c909186bcac62442e45bb790ea4'),
}
OUT = {
    'pc': (186938, 'f24ffa93fc6e446810871e7676df4dd4ab61f2fd'),
    'sl': (91092, '647055e9534efee693c9051c2ca90c04f8238644'),
}

SL_HEAD = ('时点：Round 433（2027-01-02）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，'
           '全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 538,570 字节（Round 320 起账面高记的六十六字节、'
           'Round 325 少记的一千，已在 Round 326 按逐页现量一并订正，此后只认现量）。')
SL_ROW_MAP = '| `map.html` | 189,600 | 24 | 22 |'
SL_ROW_NOW = '| `now.html` | 21,793 | 26 | 24 |'
SL_ROW_IDX = '| `index.html` | 89,243 | 19 | 18 |'
SL_BULLET = ('- Round 433 索引与站点两笔先后落地后合到 538,570（索引 `72fe243`、站点 `509d0cb`）：'
             '`map.html` 接上第 427、428 两行（788 与 718 字节）到 189,600，表后句句首推到「第 428 行」、'
             '链尾那句从 82 字节接到 150；'
             '`now.html` 四张卡进 432 与 431 两张（465 与 510），退掉 428 与 427 两张（478 与 510，合计 988），'
             '卡片净减 13、台账句五处等长换、字节一分不动，整页净减 13 到 21,793；'
             '`index.html` 的 `Latest` 段续 R431 与 R432 两段共 727 字节到 89,243；'
             '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。')

PC_P1 = ('索引两页 `72fe243`（载荷 `62c2685`：`docs/ci/r433-index.py` 与 runner `.github/workflows/r433-index.yml` 同笔，'
         '`paths` 指 runner 自身路径）：`index-tail.md` 233,745 → 235,716（+1,971，316 → 318 行，'
         '接第 428、429 两行各 1,113 与 858 字节，表行二百七十八 → 二百八十条、数据 153–429）；'
         '`rounds/README.md` 210,840 → 212,025（+1,185，537 → 539 行，两行各 658 与 527 字节，'
         '份数句等长换成「到 Round 428，共三百九十四份」，不占字节）。')
PC_P2 = ('站点三页 `509d0cb`（载荷 `00d5c1d`，runner `.github/workflows/r433-site.yml` 与载荷同笔）：'
         '`map.html` 188,026 → 189,600（第 427、428 两行 788 与 718 字节，`</table>` 随两行下移到第 607 行，'
         '表后句句首推到「第 428 行」、链尾那句从 82 字节接到 150）；'
         '`now.html` 21,806 → 21,793（四张卡进 432 与 431 两张 465 与 510，退掉 428 与 427 两张 478 与 510、'
         '合计 988，卡片净减 13、台账句五处等长换、字节一分不动，整页净减 13）；'
         '`index.html` 88,516 → 89,243（`Latest` 续 R431 与 R432 两段 389 与 338 共 727 字节，'
         '末行两处 `round-430` 与一处「第 430 轮」等长换到 432，字节不动）。')
PC_P3 = ('另记三处：这一笔是 R433 自己的索引与站点各一笔、末者建档，不再补欠账，所以索引与站点在同一轮落地；'
         '`now.html` 的反向瘦身这回不是「新卡比旧卡短」那类老账——新卡合计 975、退掉合计 988，只差 13 字节，'
         '台账句五处（档案名、份数、表行、字节、行号）全等长，只看 −13 很容易误判成「没换卡」，得靠 `diff` 认出五处换字；'
         '`map.html` 的链尾那句从 82 字节接到 150、净加 68，与前几轮每次续 68 的写法一致，但这一轮是「两行 ＋ 一句」'
         '三段相加才对上 1,574；再记一笔流程上的：站点载荷照上一笔改写时 `ROOT` 少退一级（脚本在 `ci/`、不是 `docs/ci/`），'
         '干跑直接报 `FileNotFoundError: /tmp/r433/site/ci/map.html`，两仓层数不同这一条此后进运行须知。')
PC_P4 = ('结构数照旧现量：`map.html` 的 `<tr><td>` 438 → 440，「表已排到第」仍只一处、落点从第 606 行到第 608 行，'
         '`<table` 与 `</table>` 各 4，末个 `</table>` 从第 605 行到第 607 行；这一轮将「两把尺」的口径订正过来——'
         '全文 440 处里只有 316 处落在行首，另 124 处带六空格缩进（大表内 99、另三张表 25），'
         '前几轮记的「两把尺同值」实际只量了一把，此后两数分列、不再合并写。'
         '`now.html` 卡片仍四张，序为 432–429；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。')
PC_P5 = ('十六页合计按现量相加：536,282 → 538,570（三页 298,348 → 300,636，净涨 2,288：'
         '`map.html` 1,574、`now.html` −13、`index.html` 727；其余十三页一字未动）。'
         '五份描述型台账随本笔一起到 {total} 字节（核对单 {pc}、短链总账 {sl}、阅读地图 {rm}、导航审计 {na}、对账页 {sa}），'
         '比上一笔的 508,510 长出 {diff} 字节；这一笔仍是短链与核对单同支先落、其余三份另一支随后，两轮之间的账才对得上。')


def edit_pc(lines, s):
    total = sum(s.values())
    p5 = PC_P5.format(total=format(total, ','), pc=format(s['pc'], ','), sl=format(s['sl'], ','),
                      rm=format(s['rm'], ','), na=format(s['na'], ','), sa=format(s['sa'], ','),
                      diff=format(total - PREV_TOTAL, ','))
    new = ['### Round 433', '', PC_P1, '', PC_P2, '', PC_P3, '', PC_P4, '', p5]
    assert lines[981].startswith('十六页合计按现量相加：534,207 → 536,282'), lines[981][:40]
    assert lines[982] == '' and lines[983] == '', repr((lines[982], lines[983]))
    assert lines[971].strip() == '### Round 431', lines[971]
    out = lines[:982] + [''] + new + lines[983:]
    return NL.join(out)


def edit_sl(lines, s):
    assert lines[2].startswith('时点：Round 431（2027-01-02）。'), lines[2][:40]
    assert lines[10] == '| `map.html` | 188,026 | 24 | 22 |', lines[10]
    assert lines[13] == '| `now.html` | 21,806 | 26 | 24 |', lines[13]
    assert lines[15] == '| `index.html` | 88,516 | 19 | 18 |', lines[15]
    assert lines[308].startswith('- Round 431 索引与站点两笔先后落地后合到 536,282'), lines[308][:40]
    out = lines[:]
    out[2] = SL_HEAD
    out[10] = SL_ROW_MAP
    out[13] = SL_ROW_NOW
    out[15] = SL_ROW_IDX
    out = out[:309] + [SL_BULLET] + out[309:]
    return NL.join(out)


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
    assert sum(FINAL.values()) == 513733, sum(FINAL.values())
    if dry:
        print('DRY：不落盘')
        return 0
    PC.write_text(out['pc'], encoding='utf-8')
    SL.write_text(out['sl'], encoding='utf-8')
    print('已落盘两份')
    return 0


if __name__ == '__main__':
    sys.exit(main())
