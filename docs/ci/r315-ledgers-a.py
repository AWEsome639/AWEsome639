import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PUB = ROOT / 'docs/publish-checks.md'
INV = ROOT / 'docs/shortlink-inventory.md'

P1 = ("**断言里的常数，宁可写成「旧值 + 1」也不手打。** Round 315 的索引载荷又将常数写歪了一处："
    "`assert new_t.count('| 314 |') == 2`，可补记页里原本一处 `| 314 |` 都没有，插完也只有一处，跑红就红在 `== 2` 上。"
    "改 `assert new_t.count('| 314 |') == TAIL_OLD.count('| 314 |') + 1`，判据从解量里长出来，往后页面多出同形字也不怕。"
    "上一轮刚将「断言常数要自己对一遍」写进这页，这一轮就照着犯，可见手打的数不能算过。")
P2 = ("**回执字节不等，先 diff 认字。** 站点载荷推上去回执 5,202、本机 5,273，差 71 字节；`diff` 一看，"
    "只是我在 MCP 里少抄了末尾一行 `assert`（核四张卡顺序那条），功能不受影响。若当时先判成编码事故，就要白改一遍载荷。"
    "数与数对不上时，先将两边摊开认字，比猜快。")

pub = PUB.read_text(encoding='utf-8')
assert pub.count('**断言也会写错，每条都要对得上真值。**') == 1
assert pub.endswith('\n')
new_pub = pub.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n'

inv = INV.read_text(encoding='utf-8')
L = inv.split('\n')
s3 = L[2]
assert s3.count('Round 314（2027-01-01）') == 1
assert s3.count('页面合计 393,109 字节。') == 1
s3 = s3.replace('Round 314（2027-01-01）', 'Round 315（2027-01-01）')
s3 = s3.replace('页面合计 393,109 字节。', '页面合计 394,434 字节。')
L[2] = s3

for anchor, old, new in [('| `map.html` |', '| 96,368 |', '| 97,246 |'),
                         ('| `now.html` |', '| 21,904 |', '| 21,935 |'),
                         ('| `index.html` |', '| 36,903 |', '| 37,319 |')]:
    hits = [i for i, l in enumerate(L) if l.startswith(anchor) and old in l]
    assert len(hits) == 1, (anchor, hits)
    i = hits[0]
    assert L[i].count(old) == 1, (anchor, L[i])
    L[i] = L[i].replace(old, new)

B = ("- Round 315 换数到 R315：`map.html` 接上第 314 行、表后句改到第 314 行并注明这一行是 R315 补的、到 97,246"
    "（长 878 字节）；`now.html` 的四张卡从 310–313 换到 311–314，新卡 513 字节、挤掉的 310 那行 485，两下相减长 28 字节，"
    "台账句里只多三字节（十一万一千一百二十七比十万九千六百六十七多一位），全页长 31 字节；"
    "`index.html` 的 `Latest` 补 R314 一段、末句改指 `round-314`、到 37,319（长 416）。"
    "三页合计 393,109 → 394,434（+1,325）。短链仍二百六十七处，这一轮一张未增。")
tail = [i for i, l in enumerate(L) if l.startswith('- Round 314 换数到 R314：')]
assert len(tail) == 1, tail
t = tail[0]
L = L[:t + 1] + [B] + L[t + 1:]
new_inv = '\n'.join(L)
assert new_inv.count('Round 315（2027-01-01）') == 1
assert new_inv.count('394,434') == 2

if os.environ.get('DRY'):
    print('dry', len(new_pub.encode()), len(new_inv.encode()))
    sys.exit(0)

PUB.write_text(new_pub, encoding='utf-8')
INV.write_text(new_inv, encoding='utf-8')
print('done', len(new_pub.encode()), len(new_inv.encode()))
