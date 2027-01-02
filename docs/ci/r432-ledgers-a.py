#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R432 台账A支载荷。"""
import hashlib
import os
import sys
from pathlib import Path

NL = chr(10)
ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SA = ROOT / 'docs/rounds/sums-audit.md'

FINAL = {'pc': 183694, 'sl': 90456, 'rm': 132389, 'na': 93255, 'sa': 8716}

IN = {
    'pc': (180034, 'f80c5e95fce047ee5ef8c3db2b674b51f8e41f2c'),
    'sl': (89825, 'a8500978cb8ff60e46d93dcce3ffef9c44c7dfa4'),
}
OUT = {
    'pc': (183694, '0c91d210106f6c90c3ac0ab961b4479bdf339789'),
    'sl': (90456, '91926154846b9c909186bcac62442e45bb790ea4'),
}

# ---- A 支：短链总账 ----------------------------------------------------------
SL_HEAD = ('时点：Round 431（2027-01-02）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，'
           '全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 536,282 字节（Round 320 起账面高记的六十六字节、'
           'Round 325 少记的一千，已在 Round 326 按逐页现量一并订正，此后只认现量）。')
SL_ROW_MAP = '| `map.html` | 188,026 | 24 | 22 |'
SL_ROW_NOW = '| `now.html` | 21,806 | 26 | 24 |'
SL_ROW_IDX = '| `index.html` | 88,516 | 19 | 18 |'
SL_BULLET = ('- Round 431 索引与站点两笔先后落地后合到 536,282（索引 `77b02d5`、站点 `6aa95b3` 与订正 `f59ea1d`）：'
             '`map.html` 接上第 425、426 两行（671 与 651 字节）到 188,026，表后句句首推到「第 426 行」、又在链尾前补一句 68 字节；'
             '`now.html` 四张卡进 430 与 429 两张（431 与 510），退掉 428 与 427 两张（455 与 510，合计 965），'
             '卡片净减 24、台账句长三字节，整页净减 21 到 21,806；'
             '`index.html` 的 `Latest` 段续 R429 与 R430 两段共 704 字节到 88,516；'
             '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。')

# ---- A 支：核对单 ------------------------------------------------------------
PC_P1 = ('索引两页 `77b02d5`（载荷 `80382bc`：`docs/ci/r431-index.py` 与 runner `.github/workflows/r431-index.yml` 同笔，'
         '`paths` 指 runner 自身路径）：`index-tail.md` 232,091 → 233,745（+1,654，314 → 316 行，'
         '接第 426、427 两行各 887 与 765 字节，表行二百七十六 → 二百七十八条、数据 153–427）；'
         '`rounds/README.md` 209,691 → 210,840（+1,149，535 → 537 行，两行各 621 与 523 字节，'
         '份数句换到「到 Round 426，共三百九十二份」，多一字、长三字节）。')
PC_P2 = ('站点三页 `6aa95b3`（载荷 `a7ee8c5`，runner `.github/workflows/r431-site.yml` 与载荷同笔；'
         '另有一笔订正 `b0bc183` → `f59ea1d`）：`map.html` 186,634 → 188,026（第 425、426 两行 671 与 651 字节，'
         '`</table>` 随两行下移到第 605 行，表后句句首推到「第 426 行」、链尾前再补一句 68 字节）；'
         '`now.html` 21,827 → 21,806（四张卡进 430 与 429 两张 431 与 510，退掉 428 与 427 两张 455 与 510，'
         '卡片净减 24、台账句长三字节，整页净减 21）；'
         '`index.html` 87,812 → 88,516（`Latest` 续 R429 与 R430 两段共 704 字节，'
         '末行两处 `round-428` 与一处「第 428 轮」等长换到 430，字节不动）。')
PC_P3 = ('另记三处：这一笔补的是 R429、R430 两轮欠下的索引与站点各一笔——索引与站点同时只差两轮，所以章头落在补的这一轮；'
         '`now.html` 的台账句这一轮多出一枚「百」——手写时写成「二百三十三万三千七百四十五」，读着照样顺、只多两个汉字、长六字节，'
         '落地 21,812，而字节断言锁的是大小、锁不住这种「字数正好凑对」的错，是逐页 `diff` 才认出来的，'
         '订正笔 `f59ea1d` 改回「二十三万三千七百四十五」方落 21,806——也正因此，`f59ea1d` 那一笔的增量是 −6 而不是 −21；'
         '`map.html` 的两句话（句首与链尾）都写着「第 424 行」，必须先将句子改净再插行，'
         '`now.html` 四卡切片只删 108 与 109 两张、留 106 与 107 在原位，收尾 `</ul>` 仍落在第 110 行。')
PC_P4 = ('结构数照旧现量：`map.html` 的 `<tr><td>` 436 → 438，`<table` 与 `</table>` 各 4，'
         '「表已排到第」仍只一处、落点从第 604 行到第 606 行，末个 `</table>` 从第 603 行到第 605 行；'
         '四张表的行仍全在行首、没有一行缩进，所以「全文出现次数」与「行首出现次数」两把尺同值 438。'
         '`now.html` 卡片仍四张，序为 430–427；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。'
         '另有两处口径写准：`now.html` 净减 21 是两笔相加——换卡 −24（进 431 与 510、退 455 与 510），'
         '台账句 +3（补记字节从「二十三万二千零九十一」换成「二十三万三千七百四十五」，多一字、长 3 字节；'
         '档案名、份数、表行、行号另四处等长换），只看 −21 会误判成「只换了两张卡」；'
         '`map.html` 净增 1,392 与 R429 那笔的 1,393 只差一字节，增量相近不代表照抄，'
         '判落地只认 `git log` 的数据提交、`ls-tree` 的字节与内容 sha1 三样。')
PC_P5 = ('十六页合计按现量相加：534,207 → 536,282（三页 296,273 → 298,348，净涨 2,075：'
         '`map.html` 1,392、`now.html` −21、`index.html` 704；其余十三页一字未动）。'
         '五份描述型台账随本笔一起到 {total} 字节（核对单 {pc}、短链总账 {sl}、阅读地图 {rm}、导航审计 {na}、对账页 {sa}），'
         '比上一笔的 502,821 长出 {diff} 字节；这一笔仍是短链与核对单同支先落、其余三份另一支随后，两轮之间的账才对得上。')


def edit_pc(lines, s):
    total = s['pc'] + s['sl'] + s['rm'] + s['na'] + s['sa']
    p5 = PC_P5.format(total=format(total, ','), pc=format(s['pc'], ','), sl=format(s['sl'], ','),
                      rm=format(s['rm'], ','), na=format(s['na'], ','), sa=format(s['sa'], ','),
                      diff=format(total - 502821, ','))
    new = ['### Round 431', '', PC_P1, '', PC_P2, '', PC_P3, '', PC_P4, '', p5]
    assert lines[970].startswith('十六页合计按现量相加：532,084 → 534,207'), lines[970][:40]
    assert lines[960].strip() == '### Round 429', lines[960]
    out = lines[:971] + new + lines[971:]
    return NL.join(out)


def edit_sl(lines, s):
    assert lines[2].startswith('时点：Round 429（2027-01-02）。'), lines[2][:40]
    assert lines[10] == '| `map.html` | 186,634 | 24 | 22 |', lines[10]
    assert lines[13] == '| `now.html` | 21,827 | 26 | 24 |', lines[13]
    assert lines[15] == '| `index.html` | 87,812 | 19 | 18 |', lines[15]
    assert lines[307].startswith('- Round 429 索引与站点两笔先后落地后合到 534,207'), lines[307][:40]
    out = lines[:]
    out[2] = SL_HEAD
    out[10] = SL_ROW_MAP
    out[13] = SL_ROW_NOW
    out[15] = SL_ROW_IDX
    out = out[:308] + [SL_BULLET] + out[308:]
    return NL.join(out)


def edit_rm(lines, s):
    assert lines[4].startswith('表里的字节数是 2027-01-02 当轮（Round 429）'), lines[4][:40]
    assert '| 87,812 | `3e1df9e` |' in lines[12], lines[12][:60]
    assert '| 186,634 | `3e1df9e` |' in lines[19], lines[19][:60]
    assert '| 21,827 | `3e1df9e` |' in lines[20], lines[20][:60]
    assert lines[50].startswith('| 主索引 | 同仓 `docs/rounds/README.md` | 209,691 字节 | 一轮一行，表体止于第 425 行 |'), lines[50]
    assert '232,091 字节，表行二百七十六条（含表头两行，数据 153–425' in lines[51], lines[51][:80]
    assert '| 表体止于第 424 行 |' in lines[52], lines[52][:80]
    assert '（180,034 字节）' in lines[54] and '（89,825 字节）' in lines[54], lines[54][:80]
    assert lines[537].startswith('Round 429 索引与站点各一笔'), lines[537][:40]
    out = lines[:]
    out[4] = out[4].replace('Round 429', 'Round 431')
    out[12] = out[12].replace('| 87,812 | `3e1df9e` |', '| 88,516 | `f59ea1d` |')
    out[19] = out[19].replace('| 186,634 | `3e1df9e` |', '| 188,026 | `f59ea1d` |')
    out[20] = out[20].replace('| 21,827 | `3e1df9e` |', '| 21,806 | `f59ea1d` |')
    out[50] = out[50].replace('209,691 字节', '210,840 字节').replace('第 425 行', '第 427 行')
    out[51] = (out[51].replace('232,091 字节', '233,745 字节')
               .replace('表行二百七十六条', '表行二百七十八条')
               .replace('数据 153–425', '数据 153–427'))
    out[52] = out[52].replace('第 424 行', '第 426 行')
    out[54] = (out[54].replace('（180,034 字节）', '（%s 字节）' % format(s['pc'], ','))
               .replace('（89,825 字节）', '（%s 字节）' % format(s['sl'], ',')))
    out = out[:538] + [RM_BULLET.format(pc=format(s['pc'], ','), sl=format(s['sl'], ','))] + out[538:]
    return NL.join(out)


def edit_na(lines, s):
    assert lines[55].endswith(NA_TAIL_OLD), lines[55][-80:]
    assert lines[283].startswith('Round 429 索引与站点两笔'), lines[283][:40]
    out = lines[:]
    out[55] = out[55][:-len(NA_TAIL_OLD)] + NA_TAIL_NEW
    out = out[:284] + [NA_BULLET] + out[284:]
    return NL.join(out)


def edit_sa(lines, s):
    assert lines[93].startswith('| R429 | `3e1df9e` |'), lines[93]
    assert lines[94] == '', repr(lines[94])
    out = lines[:94] + [SA_ROW] + lines[94:]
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
    assert sum(FINAL.values()) == 508510, sum(FINAL.values())
    if dry:
        print('DRY：不落盘')
        return 0
    PC.write_text(out['pc'], encoding='utf-8')
    SL.write_text(out['sl'], encoding='utf-8')
    print('已落盘两份')
    return 0


if __name__ == '__main__':
    sys.exit(main())
