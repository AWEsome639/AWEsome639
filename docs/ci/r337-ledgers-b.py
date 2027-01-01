import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

RP = ROOT / 'docs/reading-map.md'
r = RP.read_text()
assert len(r.encode()) == 95754, len(r.encode())
R = r.split('\n')
assert R[4].count('当轮（Round 336）') == 1
R[4] = R[4].replace('当轮（Round 336）', '当轮（Round 337）')
for idx, old, new in [(12, '| 首页 | `index.html` | 50,441 | `0f1a5b1` |', '| 首页 | `index.html` | 51,088 | `6d45789` |'), (19, '| Map | `map.html` | 119,315 | `0f1a5b1` |', '| Map | `map.html` | 120,283 | `6d45789` |'), (20, '| Now | `now.html` | 22,114 | `0f1a5b1` |', '| Now | `now.html` | 22,148 | `6d45789` |')]:
    assert R[idx].startswith(old), R[idx][:40]
    R[idx] = R[idx].replace(old, new)
assert R[50].count('147,213 字节') == 1 and R[50].count('表体止于第 335 行') == 1
R[50] = R[50].replace('147,213 字节', '148,320 字节').replace('表体止于第 335 行', '表体止于第 336 行')
assert R[51].count('140,520 字节') == 1 and R[51].count('一百八十六条') == 1 and R[51].count('数据 153–335') == 1
R[51] = R[51].replace('140,520 字节', '141,701 字节').replace('一百八十六条', '一百八十七条').replace('数据 153–335', '数据 153–336')
assert R[52].count('表体止于第 335 行') == 1
R[52] = R[52].replace('表体止于第 335 行', '表体止于第 336 行')
assert R[54].count('72,952 字节') == 1 and R[54].count('53,678 字节') == 1
R[54] = R[54].replace('72,952 字节', '74,171 字节').replace('53,678 字节', '54,283 字节')
out = '\n'.join(R)
PS = '站点三页这一轮到 120,283 / 22,148 / 51,088（`6d45789`），十六页合计 431,453。`map.html` 接上第 336 行、两段表后句推到 336 与 335，并将第 335 行里「四卡换 334–330」改回 334–331；`now.html` 四张卡从 335–332 换到 336–333，台账句换到 `round-336.md` / 三百零一份 / 一百八十七条 / 141,701 字节 / 第 336 行；`index.html` 的 `Latest` 补 R336 一段并改指 `round-336`。'
PI = '索引两页这一轮也接上第 336 行：补记页 140,520 → 141,701、主索引 147,213 → 148,320（`40e90c5`）。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。'
out = out.rstrip('\n') + '\n\n' + PS + '\n\n' + PI + '\n'
assert out.count('0f1a5b1') == 1, out.count('0f1a5b1')
assert out.count('6d45789') == 1
assert out.count('431,453') == 1
print('reading-map', len(r.encode()), '->', len(out.encode()))

NP = ROOT / 'docs/site-nav-audit.md'
n = NP.read_text()
assert len(n.encode()) == 49361, len(n.encode())
N = n.split('\n')
assert N[10].startswith('| `index.html` | 50,441 | 16 | — |')
N[10] = N[10].replace('| 50,441 |', '| 51,088 |')
assert N[17].count('| 119,315 |') == 1 and N[17].count('R336 补第 335 行） |') == 1
N[17] = N[17].replace('| 119,315 |', '| 120,283 |').replace('R336 补第 335 行） |', 'R336 补第 335 行，R337 补第 336 行） |')
assert N[20].startswith('| `now.html` | 22,114 | 11 | — ')
N[20] = N[20].replace('| 22,114 |', '| 22,148 |')
assert N[55].count('R336 复算 429,804。') == 1
N[55] = N[55].replace('R336 复算 429,804。', 'R336 复算 429,804。R337 复算 431,453。')
out2 = '\n'.join(N)
P5 = 'Round 337 三页一笔、两仓次序照旧：`map.html` 接上第 336 行（新行 899 字节、连换行 900，两段表后句各续 34），并将第 335 行里「四卡换 334–330」改回 334–331（全等长），`now.html` 四张卡从 335–332 换到 336–333、新卡 597 换掉 332 那行 572、台账句五处替换净长正九，全页到 22,148，`index.html` 的 `Latest` 补 R336 一段、末句改指 `round-336`；三页 191,870 → 193,519。这一轮的两把尺：以 `<tr><td>` 开头的行按行首数从 223 到 224，同一串当子串数从 347 到 348；`now.html` 删掉 332 那张后 `round-332.md` 全页归零，`index.html` 末行改指后 `round-335` 也归零（它只在那末行里占两处）、新名恰两处。'
out2 = out2.rstrip('\n') + '\n\n' + P5 + '\n'
assert out2.count('431,453') == 1, out2.count('431,453')
print('site-nav-audit', len(n.encode()), '->', len(out2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RP.write_text(out)
NP.write_text(out2)
