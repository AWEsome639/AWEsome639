import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

p1 = ROOT / 'docs/reading-map.md'
p2 = ROOT / 'docs/site-nav-audit.md'

r = p1.read_text(encoding='utf-8')
a = p2.read_text(encoding='utf-8')

# ---------- reading-map.md ----------
OLD_T = '当轮（Round 316）'
NEW_T = '当轮（Round 317）'
assert r.count(OLD_T) == 1
r = r.replace(OLD_T, NEW_T)
assert r.count(OLD_T) == 0

page_pairs = [
    ('| 37,717 | `f95956a` |', '| 38,100 | `eed9376` |'),
    ('| 98,121 | `f95956a` |', '| 98,998 | `eed9376` |'),
    ('| 21,908 | `f95956a` |', '| 21,866 | `eed9376` |'),
]
for x, y in page_pairs:
    assert r.count(x) == 1, x
    r = r.replace(x, y)

idx_pairs = [
    ('| 123,238 字节 | 一轮一行，表体止于第 315 行 |',
     '| 124,009 字节 | 一轮一行，表体止于第 316 行 |'),
    ('| 112,605 字节，表行一百六十六条（含表头两行，数据 153–315，',
     '| 114,001 字节，表行一百六十七条（含表头两行，数据 153–316，'),
    ('| 表体止于第 315 行 | 按页反查', '| 表体止于第 316 行 | 按页反查'),
]
for x, y in idx_pairs:
    assert r.count(x) == 1, x
    r = r.replace(x, y)

P1 = ('四份描述型台账这一轮收口到 396,898：核对单 50,503 → 51,387、'
      '短链总账 40,258 → 41,002（`36d00f7`）、本页与导航审计随之换数。\n\n'
      '索引两页也在这一轮接上第 316 行：补记页 112,605 → 114,001、'
      '主索引 123,238 → 124,009（`f1f940f`）；站点三页 98,121 → 98,998 / '
      '21,908 → 21,866 / 37,717 → 38,100（`eed9376`），十六页合计停在 396,898。'
      '两条新行写的都是 R316 那一轮的账：五笔数据、两仓、四张台账加一份建档。')
assert '四份描述型台账这一轮收口到 396,898' not in r
new_r = r.rstrip('\n') + '\n\n' + P1 + '\n'
assert new_r.count('396,898') == r.count('396,898') + 2
assert new_r.count('38,100') == r.count('38,100') + 1

# ---------- site-nav-audit.md ----------
nav_pairs = [
    ('| `index.html` | 37,717 | 16 |', '| `index.html` | 38,100 | 16 |'),
    ('| `now.html` | 21,908 | 11 |', '| `now.html` | 21,866 | 11 |'),
    ('| `map.html` | 98,121 | 12 |', '| `map.html` | 98,998 | 12 |'),
]
for x, y in nav_pairs:
    assert a.count(x) == 1, x
    a = a.replace(x, y)

OLD_MAP_TAIL = 'R316 补第 315 行）'
NEW_MAP_TAIL = 'R316 补第 315 行，R317 补第 316 行）'
assert a.count(OLD_MAP_TAIL) == 1
a = a.replace(OLD_MAP_TAIL, NEW_MAP_TAIL)
assert a.count('R317 补第 316 行') == 1

OLD_SUM = 'R316 复算 395,680。'
NEW_SUM = 'R316 复算 395,680。R317 复算 396,898。'
assert a.count(OLD_SUM) == 1
a = a.replace(OLD_SUM, NEW_SUM)
assert a.count('R317 复算 396,898') == 1

LAST = ('- R317（2027-01-01）：`map.html` 轮次表接上第 316 行、到 98,998（长 877 字节）；'
        '`now.html` 四张卡 312–315 换到 313–316、到 21,866（短 42 字节——新卡 473、'
        '挤掉的 312 那行 512，相减短 39 字节，台账句里「二百八十→二百八十一」多三字节、'
        '「十一万二千六百零五→十一万四千零一」少六字节，相抵净短 3 字节），'
        '台账句同时换到 `round-316.md` / 二百八十一份 / 一百六十七条 / 114,001 字节、第 316 行；'
        '`index.html` 的 `Latest` 补 R316 一段、到 38,100（长 383 字节），末句改指 `round-316`；'
        '三页合计 395,680 → 396,898。这一轮 now 与首页两支又栽在 `assert` 上：'
        '缩进多抄了一个空格，行内 `315` 数成两处、实际三处。')
assert 'R317（2027-01-01）' not in a
new_a = a.rstrip('\n') + '\n' + LAST + '\n'
assert new_a.count('R317（2027-01-01）') == 1
assert new_a.count('396,898') == a.count('396,898') + 1

if os.environ.get('DRY'):
    print('reading-map', len(r.encode()), '->', len(new_r.encode()))
    print('site-nav-audit', len(a.encode()), '->', len(new_a.encode()))
    sys.exit(0)

p1.write_text(new_r, encoding='utf-8')
p2.write_text(new_a, encoding='utf-8')
print('reading-map', len(new_r.encode()))
print('site-nav-audit', len(new_a.encode()))
