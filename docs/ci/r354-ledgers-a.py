import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

PC_ADD = [
    '这一轮三页共长 1,722 字节。`map.html` 接上第 353 行（新行 1,025 字节、连换行 1,026），到 138,862；两段表后句各续一句并推到 353 与 352，各 34 字节、合 68。`now.html` 四张卡换 353–350（新卡 556 字节，挤掉的 349 那张 548），台账句五处换字（`round-353.md` / 三百一十八份 / 二百零四条 / 十六万二千七百字节 / 第 353 行）由 406 到 397，净短 1，到 22,082。`index.html` 的 `Latest` 段末续 R353 一段 629 字节，末行两处改指 `round-353`，到 62,016。',
    '索引两页先落地：补记页 161,295 → 162,700（新行 1,404 字节，插在第 352 行之后、表后订正条之前），主索引 167,753 → 169,186（份数句到「Round 36 到 Round 353，共三百一十八份」，同行末续 R353 段 999 字节，表体接上 `| 353 |` 行 433 字节）。落地 162,700 与 169,186，与干跑一字不差。',
    '这一轮三处新坑。两处是常数猜小：「三百一十六份」改前真值三枚（份数句、新表行、新段各一），`457,460` 真值两枚，照一枚写都会红；第三处是建档表里的合计与增量，初写 5,430 与 +72，真值 5,431 与 +73，两者同长、`ls-tree` 看不出，只能 `git show` 读字并另追一小片改字。另有两处干跑即红的自家疏漏：`now.html` 删掉被挤那张后，卡片顺序断言的范围越了界；首页末行改指后 `round-352` 归零，断言按一写就错。',
    '这一轮两处常数仍是现量：`map.html` 行数 610 → 611（`wc -l` 计法），以 `<tr><td>` 开头的行 240 → 241、同一串当子串 364 → 365。',
    '十六页合计按现量相加：459,172 → 460,894。',
]

SL_OLD_POINT = '时点：Round 353（2027-01-01）。'
SL_NEW_POINT = '时点：Round 354（2027-01-01）。'

SL_SEG = 'Round 354 三页再长 1,722 字节：`map.html` 接上第 353 行（新行 1,025 字节、连换行 1,026，两段表后句各续一句并推到 353 与 352，合 68），到 138,862；`now.html` 四张卡换 353–350（新卡 556 换掉 349 那张 548，台账句 406 → 397），净短 1，到 22,082；`index.html` 的 `Latest` 段末续 R353 一段 629 字节，到 62,016。十六页合计 459,172 → 460,894。页面所引图床短链皆为三十天签名票据，到期需替换。'

ROW_MAP_OLD = '| `map.html` | 137,768 | 24 | 22 |'
ROW_MAP_NEW = '| `map.html` | 138,862 | 24 | 22 |'
ROW_NOW_OLD = '| `now.html` | 22,083 | 26 | 24 |'
ROW_NOW_NEW = '| `now.html` | 22,082 | 26 | 24 |'
ROW_IDX_OLD = '| `index.html` | 61,387 | 19 | 18 |'
ROW_IDX_NEW = '| `index.html` | 62,016 | 19 | 18 |'

# ---------- publish-checks ----------
s = PC.read_text()
assert s.endswith('\n')
p0 = len(s.encode())
assert p0 == 97750, p0
assert s.rstrip('\n').endswith('十六页合计按现量相加：457,460 → 459,172。')
assert s.count('459,172') == 1
assert s.count('460,894') == 0
assert s.count('457,460') == 2
add = '\n\n'.join(PC_ADD)
t = s.rstrip('\n') + '\n\n### Round 354\n\n' + add + '\n'
p1 = len(t.encode())
print('publish-checks', p0, '->', p1, 'seg', len(add.encode()))
assert t.endswith('。\n')
assert t.count('460,894') == 1
assert t.count('459,172') == 2

# ---------- shortlink-inventory ----------
r = SL.read_text()
assert r.endswith('\n\n')
c0 = len(r.encode())
assert c0 == 63615, c0
assert r.count(SL_OLD_POINT) == 1
assert r.count('459,172') == 2
assert r.count(ROW_MAP_OLD) == 1
assert r.count(ROW_NOW_OLD) == 1
assert r.count(ROW_IDX_OLD) == 1
v = r.replace(SL_OLD_POINT, SL_NEW_POINT, 1)
v = v.replace('页面合计 459,172 字节', '页面合计 460,894 字节', 1)
v = v.replace(ROW_MAP_OLD, ROW_MAP_NEW, 1)
v = v.replace(ROW_NOW_OLD, ROW_NOW_NEW, 1)
v = v.replace(ROW_IDX_OLD, ROW_IDX_NEW, 1)
M = v.split('\n')
assert M[-1] == '' and M[-2] == ''
w = '\n'.join(M[:-2]).rstrip('\n') + '\n\n' + SL_SEG + '\n\n'
c1 = len(w.encode())
print('shortlink-inventory', c0, '->', c1, 'seg', len(SL_SEG.encode()))
assert w.endswith('到期需替换。\n\n')
assert w.count('460,894') == 2
assert w.count('459,172') == 2
assert w.count('Round 354') == 2

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(t)
SL.write_text(w)
