import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

RP = ROOT / 'docs/reading-map.md'
r = RP.read_text()
assert len(r.encode()) == 95115, len(r.encode())
R = r.split('\n')
assert R[4].count('Round 335') == 1
assert R[4].count('当轮（Round 335）') == 1
R[4] = R[4].replace('当轮（Round 335）', '当轮（Round 336）')
for idx, old, new in [(12, '| 首页 | `index.html` | 49,723 | `8d90b1f` |', '| 首页 | `index.html` | 50,441 | `0f1a5b1` |'), (19, '| Map | `map.html` | 118,344 | `8d90b1f` |', '| Map | `map.html` | 119,315 | `0f1a5b1` |'), (20, '| Now | `now.html` | 22,121 | `8d90b1f` |', '| Now | `now.html` | 22,114 | `0f1a5b1` |')]:
    assert R[idx].startswith(old), R[idx][:40]
    R[idx] = R[idx].replace(old, new)
assert R[50].count('146,012 字节') == 1 and R[50].count('表体止于第 334 行') == 1
R[50] = R[50].replace('146,012 字节', '147,213 字节').replace('表体止于第 334 行', '表体止于第 335 行')
assert R[51].count('139,401 字节') == 1 and R[51].count('一百八十五条') == 1 and R[51].count('数据 153–334') == 1
R[51] = R[51].replace('139,401 字节', '140,520 字节').replace('一百八十五条', '一百八十六条').replace('数据 153–334', '数据 153–335')
assert R[52].count('表体止于第 334 行') == 1
R[52] = R[52].replace('表体止于第 334 行', '表体止于第 335 行')
assert R[54].count('71,881 字节') == 1 and R[54].count('53,155 字节') == 1
R[54] = R[54].replace('71,881 字节', '72,952 字节').replace('53,155 字节', '53,678 字节')
out = '\n'.join(R)
PS = '站点三页这一轮到 119,315 / 22,114 / 50,441（`0f1a5b1`），十六页合计 429,804。`map.html` 接上第 335 行、两段表后句推到 335 与 334；`now.html` 四张卡从 334–331 换到 335–332，台账句换到 `round-335.md` / 三百份 / 一百八十六条 / 140,520 字节 / 第 335 行；`index.html` 的 `Latest` 补 R335 一段并改指 `round-335`。'
PI = '索引两页这一轮也接上第 335 行：补记页 139,401 → 140,520、主索引 146,012 → 147,213（`d097095`）。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。'
out = out.rstrip('\n') + '\n\n' + PS + '\n\n' + PI + '\n'
assert out.count('8d90b1f') == 1, out.count('8d90b1f')
assert out.count('0f1a5b1') == 1
print('reading-map', len(r.encode()), '->', len(out.encode()))

NP = ROOT / 'docs/site-nav-audit.md'
n = NP.read_text()
assert len(n.encode()) == 48673, len(n.encode())
N = n.split('\n')
assert N[10].startswith('| `index.html` | 49,723 | 16 | — |')
N[10] = N[10].replace('| 49,723 |', '| 50,441 |')
assert N[17].count('| 118,344 |') == 1 and N[17].count('R335 补第 334 行） |') == 1
N[17] = N[17].replace('| 118,344 |', '| 119,315 |').replace('R335 补第 334 行） |', 'R335 补第 334 行，R336 补第 335 行） |')
assert N[20].startswith('| `now.html` | 22,121 | 11 | — ')
N[20] = N[20].replace('| 22,121 |', '| 22,114 |')
assert N[55].count('R335 复算 428,122。') == 1
N[55] = N[55].replace('R335 复算 428,122。', 'R335 复算 428,122。R336 复算 429,804。')
out2 = '\n'.join(N)
P5 = 'Round 336 三页一笔、两仓次序照旧：`map.html` 接上第 335 行（新行 902 字节、连换行 903，两段表后句各续 34），`now.html` 四张卡从 334–331 换到 335–332、新卡 570 换掉 331 那行 565、台账句五处替换净长负十二，全页到 22,114，`index.html` 的 `Latest` 补 R335 一段、末句改指 `round-335`；三页 190,188 → 191,870。这一轮的两把尺：以 `<tr><td>` 开头的行按行首数从 222 到 223，同一串当子串数从 346 到 347；`now.html` 删掉 331 那张后 `round-331.md` 全页归零，`index.html` 末行改指后 `round-334` 也归零、新名恰两处。'
out2 = out2.rstrip('\n') + '\n\n' + P5 + '\n'
assert out2.count('429,804') == 2, out2.count('429,804')
print('site-nav-audit', len(n.encode()), '->', len(out2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RP.write_text(out)
NP.write_text(out2)
