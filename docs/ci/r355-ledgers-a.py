import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

PC_ADD = [
    '这一轮三页共长 1,630 字节。`map.html` 接上第 354 行（新行 1,039 字节、连换行 1,040），到 139,970；两段表后句各续一句并推到 354 与 353，各 34 字节、合 68。`now.html` 四张卡换 354–351（新卡 538 字节，挤掉的 350 那张 565），台账句五处换字（`round-354.md` / 三百一十九份 / 二百零五条 / 十六万三千九百八十一字节 / 第 354 行）由 397 到 406，净短 18，到 22,064。`index.html` 的 `Latest` 段末续 R354 一段 540 字节，末行两处改指 `round-354`，到 62,556。',
    '索引两页先落地：补记页 162,700 → 163,981（新行 1,280 字节，插在第 353 行之后、表后订正条之前），主索引 169,186 → 170,472（份数句到「Round 36 到 Round 354，共三百一十九份」，同行末续 R354 段 852 字节，表体接上 `| 354 |` 行 433 字节）。落地 163,981 与 170,472，与干跑一字不差。',
    '这一轮的坑三处。两处是常数猜小：「三百一十六份」改前真值三枚（份数句、新表行、新段各一），`457,460` 两枚，照一枚写都会红。第三处是首页的「旧名归零」：R352 真值一、R354 真值零，同一条断言两种真值，只能逐轮现量。另有一处是建档表里的合计与增量，初写 5,503 与 +72，真值 5,504 与 +73，同长替换 `ls-tree` 看不出，得另推一小片改字。',
    '这一轮两处常数仍是现量：`map.html` 行数 611 → 612（`wc -l` 计法），以 `<tr><td>` 开头的行 241 → 242、同一串当子串 365 → 366。',
    '十六页合计按现量相加：460,894 → 462,524。',
]

SL_OLD_POINT = '时点：Round 354（2027-01-01）。'
SL_NEW_POINT = '时点：Round 355（2027-01-01）。'

SL_SEG = 'Round 355 三页再长 1,630 字节：`map.html` 接上第 354 行（新行 1,039 字节、连换行 1,040，两段表后句各续一句并推到 354 与 353，合 68），到 139,970；`now.html` 四张卡换 354–351（新卡 538 换掉 350 那张 565，台账句 397 → 406），净短 18，到 22,064；`index.html` 的 `Latest` 段末续 R354 一段 540 字节，到 62,556。十六页合计 460,894 → 462,524。页面所引图床短链皆为三十天签名票据，到期需替换。'

ROW_MAP_OLD = '| `map.html` | 138,862 | 24 | 22 |'
ROW_MAP_NEW = '| `map.html` | 139,970 | 24 | 22 |'
ROW_NOW_OLD = '| `now.html` | 22,082 | 26 | 24 |'
ROW_NOW_NEW = '| `now.html` | 22,064 | 26 | 24 |'
ROW_IDX_OLD = '| `index.html` | 62,016 | 19 | 18 |'
ROW_IDX_NEW = '| `index.html` | 62,556 | 19 | 18 |'

s = PC.read_text()
assert s.endswith('\n')
p0 = len(s.encode())
assert p0 == 99460, p0
assert s.rstrip('\n').endswith('十六页合计按现量相加：459,172 → 460,894。')
assert s.count('462,524') == 0
add = '\n\n'.join(PC_ADD)
t = s.rstrip('\n') + '\n\n### Round 355\n\n' + add + '\n'
p1 = len(t.encode())
print('publish-checks', p0, '->', p1, 'seg', len(add.encode()))
assert t.endswith('。\n')
assert t.count('462,524') == 1
assert t.count('460,894') == 2

r = SL.read_text()
assert r.endswith('\n\n')
c0 = len(r.encode())
assert c0 == 64109, c0
assert r.count(SL_OLD_POINT) == 1
assert r.count('460,894') == 2
assert r.count(ROW_MAP_OLD) == 1 and r.count(ROW_NOW_OLD) == 1 and r.count(ROW_IDX_OLD) == 1
v = r.replace(SL_OLD_POINT, SL_NEW_POINT, 1)
v = v.replace('页面合计 460,894 字节', '页面合计 462,524 字节', 1)
v = v.replace(ROW_MAP_OLD, ROW_MAP_NEW, 1).replace(ROW_NOW_OLD, ROW_NOW_NEW, 1).replace(ROW_IDX_OLD, ROW_IDX_NEW, 1)
M = v.split('\n')
assert M[-1] == '' and M[-2] == ''
w = '\n'.join(M[:-2]).rstrip('\n') + '\n\n' + SL_SEG + '\n\n'
c1 = len(w.encode())
print('shortlink-inventory', c0, '->', c1, 'seg', len(SL_SEG.encode()))
assert w.endswith('到期需替换。\n\n')
assert w.count('462,524') == 2
assert w.count('460,894') == 2
assert w.count('Round 355') == 2

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(t)
SL.write_text(w)
