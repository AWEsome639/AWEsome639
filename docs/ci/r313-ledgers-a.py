import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CHK = ROOT / 'docs/publish-checks.md'
SLK = ROOT / 'docs/shortlink-inventory.md'

A1 = '**插卡是 insert，不是赋值。** R313 的站点载荷头一版写 `W[first] = CARD`，本意是「在首卡之前插一张」，实际却将 311 那张换成了 312，四卡只剩 312 / 310 / 309 三张，`now.html` 反倒短了 519 字节；更糟的是断言写成了 `== 3`，跑出来几张就断言几张，等自己盖了自己。第二版改成 `new.insert(cards[0], CARD)` 再按内容删 308，断言改写 `== 4` 才拦得住。插卡用 `insert`、换卡用赋值，两件不同的事别混；断言要写「应有几张」，不是「跑出来几张」。'

A2 = '**跑红之后先把工作树复位，再重跑。** 头一版跑红时，克隆里那三页已留着上一版的改动；若直接改载荷重跑，`git diff` 里就分不清哪一截是新载荷写的、哪一截是上一把留下的。这一轮先 `git checkout -- .` 复位、`git fetch` 取回新载荷、再干跑实跑，`git diff --stat` 只报三页各一两行，才敢认。'

B1 = '- Round 313 换数到 R313：`map.html` 接上第 312 行、表后句改到第 312 行并注明这一行是 R313 补的、到 95,461（长 913 字节）；`now.html` 的四张卡从 308–311 换到 309–312，新卡 512 字节、挤掉的 308 那行 506，两下相减长 6 字节（台账句里几处替换恰好等长，全页差额就是卡与卡的差额）；`index.html` 的 `Latest` 补 R312 一段、末句改指 `round-312`、到 36,499（长 338）。三页合计 390,532 → 391,789（+1,257）。短链仍二百六十七处，这一轮一张未增。'

C = CHK.read_text(encoding='utf-8')
assert C.count('**插卡是 insert') == 0
assert C.endswith('\n'), repr(C[-10:])
C = C.rstrip('\n') + '\n\n' + A1 + '\n\n' + A2 + '\n'

S = SLK.read_text(encoding='utf-8')
L = S.split('\n')
assert L[2].count('Round 312（2027-01-01）') == 1
assert L[2].count('390,532 字节') == 1
l2 = L[2].replace('Round 312（2027-01-01）', 'Round 313（2027-01-01）').replace('390,532 字节', '391,789 字节')
L[2] = l2
for old, new in (('| `map.html` | 94,548 |', '| `map.html` | 95,461 |'),
                 ('| `now.html` | 21,889 |', '| `now.html` | 21,895 |'),
                 ('| `index.html` | 36,161 |', '| `index.html` | 36,499 |')):
    hit = [i for i, l in enumerate(L) if l.startswith(old)]
    assert len(hit) == 1, (old, len(hit))
    L[hit[0]] = L[hit[0]].replace(old, new)
S2 = '\n'.join(L)
assert S2.endswith('\n'), repr(S2[-10:])
S2 = S2.rstrip('\n') + '\n' + B1 + '\n'

if os.environ.get('DRY'):
    print('dry', len(C.encode()), len(S2.encode()))
    sys.exit(0)

CHK.write_text(C, encoding='utf-8')
SLK.write_text(S2, encoding='utf-8')
print('ok', len(C.encode()), len(S2.encode()))
