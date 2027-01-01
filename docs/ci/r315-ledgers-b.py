import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

rm = RM.read_text(encoding='utf-8')
assert rm.count('当轮（Round 314）的 `wc -c` 实测值') == 1
rm = rm.replace('当轮（Round 314）的 `wc -c` 实测值', '当轮（Round 315）的 `wc -c` 实测值')
assert rm.count('| 首页 | `index.html` | 36,903 | `d85a36e` |') == 1
assert rm.count('| Map | `map.html` | 96,368 | `d85a36e` |') == 1
assert rm.count('| Now | `now.html` | 21,904 | `d85a36e` |') == 1
rm = rm.replace('| 首页 | `index.html` | 36,903 | `d85a36e` |', '| 首页 | `index.html` | 37,319 | `b47bc3e` |')
rm = rm.replace('| Map | `map.html` | 96,368 | `d85a36e` |', '| Map | `map.html` | 97,246 | `b47bc3e` |')
rm = rm.replace('| Now | `now.html` | 21,904 | `d85a36e` |', '| Now | `now.html` | 21,935 | `b47bc3e` |')

L = rm.split('\n')
r50 = [i for i, l in enumerate(L) if l.startswith('| 主索引 |')]
assert len(r50) == 1, r50
i = r50[0]
assert L[i].count('120,954 字节') == 1 and L[i].count('表体止于第 313 行') == 1
L[i] = L[i].replace('120,954 字节', '122,150 字节').replace('表体止于第 313 行', '表体止于第 314 行')
r51 = [i for i, l in enumerate(L) if l.startswith('| 补记 |')]
assert len(r51) == 1, r51
i = r51[0]
assert L[i].count('109,667 字节') == 1 and L[i].count('一百六十四条') == 1 and L[i].count('数据 153–313') == 1
L[i] = (L[i].replace('109,667 字节', '111,127 字节').replace('一百六十四条', '一百六十五条')
        .replace('数据 153–313', '数据 153–314'))
r52 = [i for i, l in enumerate(L) if l.startswith('| 落点顺序 |')]
assert len(r52) == 1, r52
i = r52[0]
assert L[i].count('表体止于第 313 行') == 1
L[i] = L[i].replace('表体止于第 313 行', '表体止于第 314 行')
rm2 = '\n'.join(L)
assert rm2.count('表体止于第 314 行') == 2

P1 = ("四份描述型台账这一轮收口到 394,434：核对单 48,991 → 49,878、短链总账 38,952 → 39,564（`ec9e07b`）、"
    "本页与导航审计随之换数。")
P2 = ("索引两页也在这一轮接上第 314 行：补记页 109,667 → 111,127、主索引 120,954 → 122,150（`61c6ca6`）；"
    "站点三页 96,368 → 97,246 / 21,904 → 21,935 / 36,903 → 37,319（`b47bc3e`），十六页合计停在 394,434。"
    "两条新行写的都是 R314 那一轮的账：五笔数据、两仓、四张台账加一份建档。")
assert rm2.endswith('\n')
rm3 = rm2.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n'
assert rm3.count('394,434') == 2

na = NA.read_text(encoding='utf-8')
L = na.split('\n')
hit = [i for i, l in enumerate(L) if l.startswith('| `index.html` | 36,903 | 16 |')]
assert len(hit) == 1, hit
L[hit[0]] = L[hit[0]].replace('36,903', '37,319')
hit = [i for i, l in enumerate(L) if l.startswith('| `map.html` | 96,368 | 12 |')]
assert len(hit) == 1, hit
i = hit[0]
assert L[i].count('，R314 补第 313 行） |') == 1
L[i] = L[i].replace('96,368', '97,246').replace('，R314 补第 313 行） |', '，R314 补第 313 行，R315 补第 314 行） |')
hit = [i for i, l in enumerate(L) if l.startswith('| `now.html` | 21,904 | 11 |')]
assert len(hit) == 1, hit
L[hit[0]] = L[hit[0]].replace('21,904', '21,935')
hit = [i for i, l in enumerate(L) if 'R313 复算 391,789，R314 复算 393,109。' in l]
assert len(hit) == 1, hit
L[hit[0]] = L[hit[0]].replace('R313 复算 391,789，R314 复算 393,109。',
                              'R313 复算 391,789，R314 复算 393,109。R315 复算 394,434。')
B = ("- R315（2027-01-01）：`map.html` 轮次表接上第 314 行、到 97,246（长 878 字节）；"
    "`now.html` 四张卡 310–313 换到 311–314、到 21,935（长 31 字节——新卡 513、挤掉的 310 那行 485，相减 28 字节，"
    "台账句里 `十一万一千一百二十七` 比 `十万九千六百六十七` 多一位、再加三字节），"
    "台账句同时换到 `round-314.md` / 二百七十九份 / 一百六十五条 / 111,127 字节、第 314 行；"
    "`index.html` 的 `Latest` 补 R314 一段、到 37,319（长 416 字节），末句改指 `round-314`；三页合计 393,109 → 394,434。"
    "这一轮索引那支先在断言的常数上跑红了一次。")
tail = [i for i, l in enumerate(L) if l.startswith('- R314（2027-01-01）：')]
assert len(tail) == 1, tail
t = tail[0]
L = L[:t + 1] + [B] + L[t + 1:]
na2 = '\n'.join(L)
assert na2.count('R315') >= 3

if os.environ.get('DRY'):
    print('dry', len(rm3.encode()), len(na2.encode()))
    sys.exit(0)

RM.write_text(rm3, encoding='utf-8')
NA.write_text(na2, encoding='utf-8')
print('done', len(rm3.encode()), len(na2.encode()))
