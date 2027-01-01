import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- 1. reading-map.md ----------
PR = ROOT / 'docs/reading-map.md'
SITE = ('站点三页这一轮到 134,485 / 22,069 / 59,655（`f7bc525`），十六页合计 454,143。'
        '`map.html` 接上第 349 行、两段表后句推到 349 与 348；'
        '`now.html` 四张卡从 348–345 换到 349–346，台账句换到 `round-349.md` / 三百一十四份 / 二百条 / 157,659 字节 / 第 349 行；'
        '`index.html` 的 `Latest` 补 R349 一段、末句改指 `round-349`。')
IDX = ('索引两页这一轮接上第 349 行：补记页 156,279 → 157,659、主索引 162,419 → 163,704（`bbf5612`）。'
       '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')

p = PR.read_text()
assert p.endswith('\n')
assert len(p.encode()) == 104293, len(p.encode())
assert p.count('75b1701') == 4 and p.count('452,351') == 1
PL = p.split('\n')
assert PL[4].startswith('表里的字节数是 2027-01-01 当轮（Round 349）的 `wc -c` 实测值')
PL[4] = PL[4].replace('（Round 349）', '（Round 350）', 1)
assert PL[12].startswith('| 首页 | `index.html` | 58,972 | `75b1701` |')
PL[12] = PL[12].replace('| 58,972 | `75b1701` |', '| 59,655 | `f7bc525` |', 1)
assert PL[19].startswith('| Map | `map.html` | 133,373 | `75b1701` |')
PL[19] = PL[19].replace('| 133,373 | `75b1701` |', '| 134,485 | `f7bc525` |', 1)
assert PL[20].startswith('| Now | `now.html` | 22,072 | `75b1701` |')
PL[20] = PL[20].replace('| 22,072 | `75b1701` |', '| 22,069 | `f7bc525` |', 1)
assert PL[50].startswith('| 主索引 | 同仓 `docs/rounds/README.md` | 162,419 字节 |')
assert '表体止于第 348 行' in PL[50]
PL[50] = PL[50].replace('162,419 字节', '163,704 字节', 1).replace('表体止于第 348 行', '表体止于第 349 行', 1)
assert PL[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 156,279 字节，表行一百九十九条')
PL[51] = (PL[51].replace('156,279 字节', '157,659 字节', 1)
          .replace('表行一百九十九条', '表行二百条', 1)
          .replace('数据 153–348', '数据 153–349', 1))
assert PL[52].startswith('| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 348 行 |')
PL[52] = PL[52].replace('表体止于第 348 行', '表体止于第 349 行', 1)
assert '（91,116 字节）' in PL[54] and '（61,314 字节）' in PL[54]
PL[54] = PL[54].replace('（91,116 字节）', '（92,771 字节）', 1).replace('（61,314 字节）', '（61,944 字节）', 1)
assert PL[-1] == ''
assert PL[-2].startswith('索引两页这一轮接上第 348 行')
PL.insert(len(PL) - 1, '')
PL.insert(len(PL) - 1, IDX)
PL.insert(len(PL) - 1, '')
PL.insert(len(PL) - 1, SITE)
p1 = '\n'.join(PL)
assert p1.endswith('\n')
assert p1.count('75b1701') == 1
assert p1.count('f7bc525') == 4
assert p1.count('452,351') == 1 and p1.count('454,143') == 1
assert p1.count('157,659') == 3 and p1.count('163,704') == 2
print('reading-map', 104293, '->', len(p1.encode()), 'paras', len(SITE.encode()), len(IDX.encode()))

# ---------- 2. site-nav-audit.md ----------
PSN = ROOT / 'docs/site-nav-audit.md'
ENT = ('Round 350 三页一笔、两仓次序照旧：`map.html` 接上第 349 行（新行 1,043 字节、连换行 1,044，'
       '两段表后句各续一句并推到 349 与 348），`now.html` 四张卡从 348–345 换到 349–346、'
       '新卡 548 换掉 345 那行 542、台账句短 9 字节，全页到 22,069，'
       '`index.html` 的 `Latest` 补 R349 一段与末句改指，到 59,655；'
       '三页 214,417 → 216,209，十六页 454,143；'
       '这一轮的坑：补记页那行长六十一字节（1,379 对 1,318），只现量；'
       '主索引「三百一十三份」改完仍住五枚，按四枚写必红；'
       '`map.html` 两段表后句的尾句重叠一处、改完住两枚；`now.html` 的「三百一十四份」只在台账句一处。')

sn = PSN.read_text()
assert sn.endswith('\n')
assert len(sn.encode()) == 58468, len(sn.encode())
assert sn.count('450,533') == 2 and sn.count('452,351') == 2 and sn.count('58,972') == 2
SL = sn.split('\n')
assert SL[10] == '| `index.html` | 58,972 | 16 | — |'
SL[10] = '| `index.html` | 59,655 | 16 | — |'
assert SL[17].startswith('| `map.html` | 133,373 | 12 |')
assert SL[17].endswith('R349 补第 348 行） |')
SL[17] = SL[17].replace('| `map.html` | 133,373 | 12 |', '| `map.html` | 134,485 | 12 |', 1).replace(
    'R349 补第 348 行） |', 'R349 补第 348 行，R350 补第 349 行） |', 1)
assert SL[20] == '| `now.html` | 22,072 | 11 | — （首页写作 `./`） |'
SL[20] = '| `now.html` | 22,069 | 11 | — （首页写作 `./`） |'
assert SL[55].endswith('R349 复算 452,351。')
SL[55] = SL[55] + 'R350 复算 454,143。'
assert SL[-1] == ''
assert SL[-2].startswith('Round 349 三页一笔、两仓次序照旧')
SL.insert(len(SL) - 1, '')
SL.insert(len(SL) - 1, ENT)
sn1 = '\n'.join(SL)
assert sn1.endswith('\n')
assert sn1.count('450,533') == 2
assert sn1.count('452,351') == 2 and sn1.count('454,143') == 2
assert sn1.count('58,972') == 1 and sn1.count('59,655') == 2
print('site-nav', 58468, '->', len(sn1.encode()), 'ent', len(ENT.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PR.write_text(p1)
PSN.write_text(sn1)
