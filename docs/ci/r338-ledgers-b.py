import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

S1 = '站点三页这一轮到 121,342 / 22,185 / 51,727（`67e1a14`），十六页合计 433,188。`map.html` 接上第 337 行、两段表后句推到 337 与 336；`now.html` 四张卡从 336–333 换到 337–334，台账句换到 `round-337.md` / 三百零二份 / 一百八十八条 / 142,824 字节 / 第 337 行；`index.html` 的 `Latest` 补 R337 一段、末句改指 `round-337`。'
I1 = '索引两页这一轮接上第 337 行：补记页 141,701 → 142,824、主索引 148,320 → 149,433（`51ca814`）。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。'

r = RM.read_text()
assert len(r.encode()) == 96463, len(r.encode())
RL = r.split('\n')
assert RL[4].count('Round 337') == 1
RL[4] = RL[4].replace('Round 337', 'Round 338')
assert RL[12].count('51,088') == 1 and RL[12].count('6d45789') == 1
RL[12] = RL[12].replace('51,088', '51,727').replace('6d45789', '67e1a14')
assert RL[19].count('120,283') == 1
RL[19] = RL[19].replace('120,283', '121,342').replace('6d45789', '67e1a14')
assert RL[20].count('22,148') == 1
RL[20] = RL[20].replace('22,148', '22,185').replace('6d45789', '67e1a14')
assert RL[50].count('148,320') == 1 and RL[50].count('止于第 336 行') == 1
RL[50] = RL[50].replace('148,320', '149,433').replace('止于第 336 行', '止于第 337 行')
assert RL[51].count('141,701') == 1 and RL[51].count('一百八十七条') == 1
RL[51] = RL[51].replace('141,701', '142,824').replace('一百八十七条', '一百八十八条').replace('数据 153–336', '数据 153–337')
assert RL[52].count('止于第 336 行') == 1
RL[52] = RL[52].replace('止于第 336 行', '止于第 337 行')
assert RL[54].count('74,171') == 1 and RL[54].count('54,283') == 1
RL[54] = RL[54].replace('74,171', '75,068').replace('54,283', '54,796')
assert RL[373].count('d097095') == 1 and RL[373].count('140,520') == 1
RL[373] = RL[373].replace('d097095', 'a0040dc')
assert RL[-1] == ''
RL = RL[:-1] + ['', S1, '', I1, '']
rout = '\n'.join(RL)
assert rout.count('67e1a14') == 4, rout.count('67e1a14')
assert rout.count('6d45789') == 1
assert rout.count('d097095') == 1
assert rout.count('a0040dc') == 1
assert rout.count('433,188') == 1

n = NA.read_text()
assert len(n.encode()) == 50161, len(n.encode())
NL = n.split('\n')
assert NL[10].count('51,088') == 1
NL[10] = NL[10].replace('51,088', '51,727')
assert NL[17].count('120,283') == 1 and NL[17].count('R337 补第 336 行）') == 1
NL[17] = NL[17].replace('120,283', '121,342').replace('R337 补第 336 行）', 'R337 补第 336 行，R338 补第 337 行）')
assert NL[20].count('22,148') == 1
NL[20] = NL[20].replace('22,148', '22,185')
assert NL[55].count('R337 复算 431,453。') == 1
NL[55] = NL[55].replace('R337 复算 431,453。', 'R337 复算 431,453。R338 复算 433,188。')
P5 = 'Round 338 三页一笔、两仓次序照旧：`map.html` 接上第 337 行（新行 990 字节、连换行 991，两段表后句各续 34），`now.html` 四张卡从 336–333 换到 337–334、新卡 595 换掉 333 那行 561、台账句五处替换净长正三，全页到 22,185，`index.html` 的 `Latest` 补 R337 一段与末句改指，到 51,727；三页 193,519 → 195,254，十六页 433,188；另将 `map.html` 第 335 行里那句范围的生成办法改正：大号小号一起手写，不再拿上一行逐处替换。'
assert NL[-1] == ''
NL = NL[:-1] + ['', P5, '']
nout = '\n'.join(NL)
assert nout.count('433,188') == 2, nout.count('433,188')
assert nout.count('431,453') == 1

print('reading-map', len(r.encode()), '->', len(rout.encode()), 's1', len(S1.encode()), 'i1', len(I1.encode()))
print('site-nav-audit', len(n.encode()), '->', len(nout.encode()), 'p5', len(P5.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(rout)
NA.write_text(nout)
