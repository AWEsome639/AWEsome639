import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DRY = os.environ.get('DRY')

SL = ROOT / 'docs/shortlink-inventory.md'
PC = ROOT / 'docs/publish-checks.md'

TAIL = 'Round 326 一笔三页、长 1,460 字节。`map.html` 补第 325 行（一条 `<tr>` 828 字节），两段「表已排到第 N 行」各添一句（上一段改到第 325 行并续「第 325 行是 Round 326 补的」、下一段改到第 324 行并续「第 324 行是 Round 325 补的」，各 34 字节），到 109,173（长 897）；`now.html` 四张卡从 321–324 换到 322–325，新卡 504 字节、挤掉的 321 那行 484，台账句五处替换净短三字节，相抵净长十七字节，全页到 21,803；`index.html` 的 `Latest` 补 R325 一段、末句改指 `round-325`，到 43,620（长 546）。三页 173,136 → 174,596。十六页合计按 `git ls-tree -l` 逐页现量重述：Round 325 落库后的真值是 411,070（账面 410,136 少了整整一千），本轮 412,530（+1,460）；Round 320 起这五轮账面各高记六十六字节，链上一并订正，此后合计只认十六页现量相加。'

P1 = '合计要现量求和，不拿上一轮账面加增量。这一轮把十六页逐个数了一遍，才发现 Round 320 起五轮的账面各自高了六十六字节，Round 325 又把 +1,639 写成 +639，账面 410,136 而 `git ls-tree -l` 相加是 411,070。往后每轮的合计一律由十六页现量相加得出，上一轮那个数只当参照、不当基数；账面与现量一不符，先信现量。'

P2 = '两仓的数字各取各的尺。主页仓的补记页与站点三页分属两仓，「十六页合计」与「三页合计」是两套口径，写在同一句里最容易串。这一轮将三页 173,136 → 174,596 与十六页 411,070 → 412,530 分开写、分开断，报告里也只报站点那三页的增量。'

P3 = '要查账，就把连续十几轮的提交都数一遍。只比最近一轮，看不出漂移是从哪一轮起的；拿一条 `git ls-tree -l <commit>` 的循环从 Round 315 数到 Round 325，才看清 315 至 319 五轮全对、320 起偏六十六、325 又少一千。漂移的起点会自己浮出来，比一轮一轮猜快得多。'

s = SL.read_text()
S = s.split('\n')
assert S[2].startswith('时点：Round 325（2027-01-01）。')
assert S[2].count('页面合计 410,136 字节。') == 1
assert S[10] == '| `map.html` | 108,276 | 24 | 22 |', S[10]
assert S[13] == '| `now.html` | 21,786 | 26 | 24 |', S[13]
assert S[15] == '| `index.html` | 43,074 | 19 | 18 |', S[15]
S[2] = S[2].replace('时点：Round 325（2027-01-01）。', '时点：Round 326（2027-01-01）。').replace('页面合计 410,136 字节。', '页面合计 412,530 字节（Round 320 起账面高记的六十六字节、Round 325 少记的一千，已按逐页现量一并订正）。')
S[10] = S[10].replace('108,276', '109,173')
S[13] = S[13].replace('21,786', '21,803')
S[15] = S[15].replace('43,074', '43,620')
body = '\n'.join(S).rstrip('\n') + '\n\n' + TAIL + '\n'
assert body.count('Round 326（2027-01-01）') == 1
assert body.count('412,530') == 2, body.count('412,530')
assert body.count('| `map.html` | 109,173 |') == 1

p = PC.read_text()
assert p.endswith('\n')
assert p.rstrip('\n').endswith('三遍扫描各写各的循环，读起来也比复用旧下标清楚。')
p2 = p.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n'
assert p2.count('合计要现量求和') == 1

if DRY:
    print('dry ok', len(TAIL.encode()), len(P1.encode()), len(P2.encode()), len(P3.encode()))
    sys.exit(0)

SL.write_text(body)
PC.write_text(p2)
print('written', len(body.encode()), len(p2.encode()))
