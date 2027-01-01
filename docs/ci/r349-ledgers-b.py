import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

SITE349 = ('站点三页这一轮到 133,373 / 22,072 / 58,972（`75b1701`），十六页合计 452,351。'
           '`map.html` 接上第 348 行、两段表后句推到 348 与 347；`now.html` 四张卡从 347–344 换到 348–345，'
           '台账句换到 `round-348.md` / 三百一十三份 / 一百九十九条 / 156,279 字节 / 第 348 行；'
           '`index.html` 的 `Latest` 补 R348 一段、末句改指 `round-348`。')

IDX348 = ('索引两页这一轮接上第 347 行：补记页 153,602 → 154,960、主索引 159,899 → 161,217（`0c99a27`）。'
          '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')

IDX349 = ('索引两页这一轮接上第 348 行：补记页 154,960 → 156,279、主索引 161,217 → 162,419（`e073e95`）。'
          '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')

NA_TAIL = ('Round 349 三页一笔、两仓次序照旧：`map.html` 接上第 348 行（新行 1,039 字节、连换行 1,040，'
           '两段表后句各续一句并推到 348 与 347），`now.html` 四张卡从 347–344 换到 348–345、'
           '新卡 563 换掉 344 那行 548、台账句长 3 字节，全页到 22,072，`index.html` 的 `Latest` 补 R348 一段与末句改指，到 58,972；'
           '三页 212,599 → 214,417，十六页 452,351；这一轮的坑：补记页行宽来回跳（1,318 对 1,357），只现量；'
           '主索引「三百一十二份」住三枚，改完份数句余两枚、再算上本轮表行正好三枚，按两枚写必红；'
           '`index.html` 的 `round-347` 在 `Latest` 那段零命中，全在末行两枚，改指后归零、新名两枚；'
           '`reading-map.md` 上一轮末段误抄了 R347 的索引段，这一轮改回 R348 的索引段。')

# ---- reading-map.md ----
s = RM.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 103642, len(s.encode())
assert s.count('41173b1') == 4, s.count('41173b1')
assert s.count('450,533') == 1
assert s.count('452,351') == 0
L = s.split('\n')
assert L[4].count('Round 348') == 1
L[4] = L[4].replace('Round 348', 'Round 349', 1)
for k, old, new in ((12, '58,280', '58,972'), (19, '132,265', '133,373'), (20, '22,054', '22,072')):
    assert L[k].count(old) == 1, (k, old)
    L[k] = L[k].replace(old, new, 1)
    assert L[k].count('`41173b1`') == 1, (k, L[k][:60])
    L[k] = L[k].replace('`41173b1`', '`75b1701`', 1)
assert L[50].count('161,217 字节') == 1 and L[50].count('止于第 347 行') == 1
L[50] = L[50].replace('161,217 字节', '162,419 字节', 1).replace('止于第 347 行', '止于第 348 行', 1)
assert L[51].count('154,960 字节') == 1 and L[51].count('一百九十八条') == 1
assert L[51].count('数据 153–347') == 1
L[51] = (L[51].replace('154,960 字节', '156,279 字节', 1)
              .replace('一百九十八条', '一百九十九条', 1)
              .replace('数据 153–347', '数据 153–348', 1))
assert L[52].count('表体止于第 347 行') == 1
L[52] = L[52].replace('表体止于第 347 行', '表体止于第 348 行', 1)
assert L[54].count('89,451 字节') == 1 and L[54].count('60,653 字节') == 1
L[54] = L[54].replace('89,451 字节', '91,116 字节', 1).replace('60,653 字节', '61,314 字节', 1)
dup = [k for k, l in enumerate(L) if l == IDX348]
assert len(dup) == 0
tail_old = ('索引两页这一轮接上第 346 行：补记页 152,244 → 153,602、主索引 158,689 → 159,899（`72d12a7`）。'
            '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')
pend = [k for k, l in enumerate(L) if l == tail_old]
assert len(pend) == 2, pend
L[pend[1]] = IDX348
rm_out = '\n'.join(L)
rm_out = rm_out.rstrip('\n') + '\n\n' + SITE349 + '\n\n' + IDX349 + '\n'
assert rm_out.count('452,351') == 1
assert rm_out.count('| `index.html` | 58,972 | `75b1701`') == 1
assert rm_out.count('`41173b1`') == 1
assert rm_out.rstrip().endswith('读者从索引页就能拐到对账页去。')

# ---- site-nav-audit.md ----
n = NA.read_text()
assert n.endswith('\n')
assert len(n.encode()) == 57580, len(n.encode())
assert n.count('450,533') == 2, n.count('450,533')
assert n.count('452,351') == 0
N = n.split('\n')
assert N[10] == '| `index.html` | 58,280 | 16 | — |', N[10]
N[10] = '| `index.html` | 58,972 | 16 | — |'
assert N[20] == '| `now.html` | 22,054 | 11 | — （首页写作 `./`） |', N[20]
N[20] = '| `now.html` | 22,072 | 11 | — （首页写作 `./`） |'
assert N[17].count('| `map.html` | 132,265 | 12 |') == 1
assert N[17].count('R348 补第 347 行） |') == 1
N[17] = N[17].replace('| `map.html` | 132,265 | 12 |', '| `map.html` | 133,373 | 12 |', 1)
N[17] = N[17].replace('R348 补第 347 行） |', 'R348 补第 347 行，R349 补第 348 行） |', 1)
assert N[55].count('R348 复算 450,533。') == 1
N[55] = N[55].replace('R348 复算 450,533。', 'R348 复算 450,533。R349 复算 452,351。', 1)
na_out = '\n'.join(N).rstrip('\n') + '\n\n' + NA_TAIL + '\n'
assert na_out.count('450,533') == 2, na_out.count('450,533')
assert na_out.count('452,351') == 2, na_out.count('452,351')
assert na_out.rstrip().endswith(NA_TAIL)

print('reading-map', 103642, '->', len(rm_out.encode()),
      'site', len(SITE349.encode()), 'idx', len(IDX349.encode()), 'fix', len(IDX348.encode()))
print('site-nav-audit', 57580, '->', len(na_out.encode()), 'tail', len(NA_TAIL.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(rm_out)
NA.write_text(na_out)
