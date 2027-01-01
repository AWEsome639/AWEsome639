import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DRY = os.environ.get('DRY')

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

P1 = 'Round 326 这一轮收口到 412,530：核对单 60,058 → 61,132、短链总账 47,455 → 48,503（`d9cc57a`）、本页与导航审计随之换数。这一轮最要紧的一笔不是加行，是查账：把十六页逐个数一遍，才发现 Round 320 起五轮的账面各高六十六字节、Round 325 又把 +1,639 写成 +639，真值 411,070 而账面 410,136，合计自此改由逐页现量相加。`map.html` 那两段「表已排到第 N 行」推到 325 与 324，仍是两段、仍差一轮。'

P2 = '索引两页也在这一轮接上第 325 行：补记页 125,457 → 126,814、主索引 134,607 → 135,580（`809cdc8`）；站点三页 108,276 → 109,173 / 21,786 → 21,803 / 43,074 → 43,620（`f206145`），十六页合计到 412,530。两条新行写的都是 R325 那一轮的账：五笔数据、两仓、四份台账加一份建档。'

BUL = '- R326（2027-01-01）：`map.html` 轮次表接上第 325 行、到 109,173（新行 828 字节），两段「表已排到第 N 行」一起推 —— 上一段到第 325 行并续「第 325 行是 Round 326 补的」、下一段到第 324 行并续「第 324 行是 Round 325 补的」，各 34 字节；`now.html` 四卡从 321–324 换到 322–325、新卡 504 换掉 321 那行 484，台账句换到 `round-325.md` / 二百九十份 / 一百七十六条 / 126,814 字节 / 第 325 行，到 21,803；`index.html` 的 `Latest` 补 R325 一段、到 43,620、末句改指 `round-325`，三页 173,136 → 174,596。这一轮把十六页逐页现量了一遍，才发现 R320 起五轮的账面各高六十六字节、R325 又把 +1,639 写成 +639，合计 410,136 而真值 411,070，本轮起改由现量相加得 412,530。'

r = RM.read_text()
R = r.split('\n')
assert R[4].startswith('表里的字节数是 2027-01-01 当轮（Round 325）'), R[4][:40]
R[4] = R[4].replace('（Round 325）', '（Round 326）')
assert R[12] == '| 首页 | `index.html` | 43,074 | `b88bf66` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |'
R[12] = R[12].replace('43,074', '43,620').replace('`b88bf66`', '`f206145`')
assert R[19].startswith('| Map | `map.html` | 108,276 | `b88bf66` |')
R[19] = R[19].replace('108,276', '109,173').replace('`b88bf66`', '`f206145`')
assert R[20].startswith('| Now | `now.html` | 21,786 | `b88bf66` |')
R[20] = R[20].replace('21,786', '21,803').replace('`b88bf66`', '`f206145`')
assert R[50].startswith('| 主索引 |'), R[50][:30]
R[50] = R[50].replace('134,607', '135,580').replace('表体止于第 324 行', '表体止于第 325 行')
assert R[51].startswith('| 补记 |'), R[51][:30]
R[51] = R[51].replace('125,457', '126,814').replace('一百七十五条', '一百七十六条').replace('数据 153–324', '数据 153–325')
assert R[52].startswith('| 落点顺序 |'), R[52][:30]
R[52] = R[52].replace('表体止于第 324 行', '表体止于第 325 行')
assert R[54].count('（60,058 字节）') == 1 and R[54].count('（47,455 字节）') == 1
R[54] = R[54].replace('（60,058 字节）', '（61,132 字节）').replace('（47,455 字节）', '（48,503 字节）')
assert R[-1] == ''
R.insert(len(R) - 1, P1)
R.insert(len(R) - 1, '')
R.insert(len(R) - 1, P2)
r2 = '\n'.join(R)
assert r2.count('（Round 326）') == 1
assert r2.count('135,580 字节') == 1 and r2.count('126,814 字节') == 1
assert r2.count('Round 326 这一轮收口到 412,530') == 1
assert r2.rstrip('\n').endswith('五笔数据、两仓、四份台账加一份建档。')

n = NA.read_text()
N = n.split('\n')
assert N[10] == '| `index.html` | 43,074 | 16 | — |', N[10]
N[10] = N[10].replace('43,074', '43,620')
assert N[17].startswith('| `map.html` | 108,276 | 12 |')
assert N[17].count('，R325 补第 324 行）') == 1
N[17] = N[17].replace('108,276', '109,173').replace('，R325 补第 324 行）', '，R325 补第 324 行，R326 补第 325 行）')
assert N[20].startswith('| `now.html` | 21,786 | 11 |')
N[20] = N[20].replace('21,786', '21,803')
assert N[55].count('R325 复算 410,136。') == 1
N[55] = N[55].replace('R325 复算 410,136。', 'R325 账面 410,136、现量 411,070。R326 复算 412,530（R320 起五轮账面各高六十六字节，已按逐页现量订正）。')
assert N[-1] == ''
n2 = '\n'.join(N).rstrip('\n') + '\n\n' + BUL + '\n'
assert n2.count('- R326（2027-01-01）') == 1
assert n2.count('R326 补第 325 行') == 1
assert n2.count('R326 复算 412,530') == 1
assert n2.count('| `map.html` | 109,173 |') == 1

if DRY:
    print('dry ok', len(P1.encode()), len(P2.encode()), len(BUL.encode()))
    sys.exit(0)

RM.write_text(r2)
NA.write_text(n2)
print('written', len(r2.encode()), len(n2.encode()))
