import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SI = ROOT / 'docs/shortlink-inventory.md'

PARAS = [
    '这一轮三页共长 1,818 字节：`map.html` 接上第 348 行（新行 1,039 字节、连换行 1,040，两段表后句各续一句并推到 348 与 347，合 68），到 133,373（长 1,108）；'
    '`now.html` 四张卡从 347–344 换到 348–345，新卡 563 字节、挤掉的 344 那行 548，台账句「十五万六千二百七十九」比「十五万四千九百六十」多一个汉字，净长 3，到 22,072（长 18）；'
    '`index.html` 的 `Latest` 补 R348 一段（692 字节）、末行改指 `round-348`，到 58,972（长 692）。',
    '这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第二十七轮。',
    '另记索引两页落地 156,279 与 162,419，与干跑一字不差。',
    '这一轮的坑有四处。一是补记页那行这回短了三十九字节（1,318 对 1,357），描述里换的是更紧凑的句式，行宽仍只能现量。'
    '二是主索引里「三百一十二份」住三枚（份数句、上一轮那段、上一轮的表行），改完份数句后余两枚，再挂上本轮表行里的「三百一十二份」正好三枚，按两枚写断言会红。'
    '三是 `index.html` 的 `round-347` 在 `Latest` 那一段里零命中，全在末行的 href 与链接文字上，改指后全页归零、新名正好两枚。'
    '四是短链总账的页面合计在第二行与 §六 末段各住一枚，换数时两处都要动。',
    '这一轮两处常数仍是现量：`map.html` 行数 606 → 607，以 `<tr><td>` 开头的行 235 → 236、同一串当子串 359 → 360。',
]

SI_OLD2 = '时点：Round 348（2027-01-01）。'
SI_NEW2 = '时点：Round 349（2027-01-01）。'
ROW_MAP_OLD = '| `map.html` | 132,265 | 24 | 22 |'
ROW_MAP_NEW = '| `map.html` | 133,373 | 24 | 22 |'
ROW_NOW_OLD = '| `now.html` | 22,054 | 26 | 24 |'
ROW_NOW_NEW = '| `now.html` | 22,072 | 26 | 24 |'
ROW_IDX_OLD = '| `index.html` | 58,280 | 19 | 18 |'
ROW_IDX_NEW = '| `index.html` | 58,972 | 19 | 18 |'

SI_SEG = ('Round 349 三页再长 1,818 字节：`map.html` 接上第 348 行（新行 1,039 字节、连换行 1,040，两段表后句各续一句并推到 348 与 347，合 68），'
          '到 133,373（长 1,108）；`now.html` 四张卡从 347–344 换到 348–345，新卡 563 字节、挤掉的 344 那行 548，'
          '台账句里「十五万六千二百七十九」比「十五万四千九百六十」多一个汉字、净长 3，全页到 22,072（长 18）；'
          '`index.html` 的 `Latest` 补 R348 一段 692 字节并把末句改指 `round-348`，到 58,972（长 692）。'
          '三页 212,599 → 214,417，十六页 452,351。外链皆为三十天签名票据，到期需替换。')

# ---- publish-checks.md ----
s = PC.read_text()
assert len(s.encode()) == 89451, len(s.encode())
assert s.count('这一轮的坑有四处') == 5, s.count('这一轮的坑有四处')
assert s.count('450,533') == 1
assert s.count('452,351') == 0
assert s.rstrip('\n').endswith('以 `<tr><td>` 开头的行 234 → 235、同一串当子串 358 → 359。')
pc_out = s.rstrip('\n') + '\n\n' + '\n\n'.join(PARAS) + '\n'
assert pc_out.count('这一轮的坑有四处') == 6
assert pc_out.count('450,533') == 1 and pc_out.count('452,351') == 0

# ---- shortlink-inventory.md ----
t = SI.read_text()
assert len(t.encode()) == 60653, len(t.encode())
assert t.count('450,533') == 2, t.count('450,533')
assert t.count('448,717') == 1, t.count('448,717')
assert t.count(SI_OLD2) == 1
assert t.count(ROW_MAP_OLD) == 1 and t.count(ROW_NOW_OLD) == 1 and t.count(ROW_IDX_OLD) == 1
assert t.count('450,533 字节（Round 320') == 1
T = t.split('\n')
assert T[2].startswith(SI_OLD2)
T[2] = T[2].replace('450,533', '452,351', 1)
T[2] = T[2].replace(SI_OLD2, SI_NEW2, 1)
mi = [k for k, l in enumerate(T) if l == ROW_MAP_OLD]
ni = [k for k, l in enumerate(T) if l == ROW_NOW_OLD]
ii = [k for k, l in enumerate(T) if l == ROW_IDX_OLD]
assert len(mi) == 1 and len(ni) == 1 and len(ii) == 1, (mi, ni, ii)
T[mi[0]] = ROW_MAP_NEW
T[ni[0]] = ROW_NOW_NEW
T[ii[0]] = ROW_IDX_NEW
t2 = '\n'.join(T)
assert t2.count('452,351') == 1
assert t2.count('133,373') == 1 and t2.count('22,072') == 1 and t2.count('58,972') == 1
si_out = t2.rstrip('\n') + '\n\n' + SI_SEG + '\n'
assert si_out.endswith('\n')
assert si_out.count('452,351') == 2, si_out.count('452,351')
assert si_out.rstrip().endswith(SI_SEG)

print('publish-checks', 89451, '->', len(pc_out.encode()), 'paras', [len(p.encode()) for p in PARAS])
print('shortlink', 60653, '->', len(si_out.encode()), 'seg', len(SI_SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(pc_out)
SI.write_text(si_out)
