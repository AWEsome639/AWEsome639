import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

RM_SITE = ('站点三页这一轮到 132,265 / 22,054 / 58,280（`41173b1`），十六页合计 450,533。'
           '`map.html` 接上第 347 行、两段表后句推到 347 与 346；`now.html` 四张卡从 346–343 换到 347–344，'
           '台账句换到 `round-347.md` / 三百一十二份 / 一百九十八条 / 154,960 字节 / 第 347 行；'
           '`index.html` 的 `Latest` 补 R347 一段、末句改指 `round-347`。')
RM_IDX = ('索引两页这一轮接上第 346 行：补记页 152,244 → 153,602、主索引 158,689 → 159,899（`72d12a7`）。'
          '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')

NA_TAIL = ('Round 348 三页一笔、两仓次序照旧：`map.html` 接上第 347 行（新行 1,046 字节、连换行 1,047，两段表后句各续一句并推到 347 与 346），'
           '`now.html` 四张卡从 346–343 换到 347–344、新卡 551 换掉 343 那行 563、台账句字节持平，全页到 22,054，'
           '`index.html` 的 `Latest` 补 R347 一段与末句改指，到 58,280；三页 210,783 → 212,599，十六页 450,533；'
           '这一轮的坑：补记页行宽与上一轮等长、仍只现量；两段表后句尾锚同句，按行号分开改，改后两段字节相等，拿「必须不同」断言第二段必红；'
           '卡片扫描范围按「起址加两百行」写会越过文件尾抛 IndexError。')

# ---- reading-map.md ----
s = RM.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 102991, len(s.encode())
assert s.count('450,533') == 0
assert s.count('（Round 347）的 `wc -c`') == 1
s = s.replace('（Round 347）的 `wc -c`', '（Round 348）的 `wc -c`')
assert s.count('| 首页 | `index.html` | 57,567 | `0460a54` |') == 1
assert s.count('| Map | `map.html` | 131,150 | `0460a54` |') == 1
assert s.count('| Now | `now.html` | 22,066 | `0460a54` |') == 1
s = s.replace('| 首页 | `index.html` | 57,567 | `0460a54` |', '| 首页 | `index.html` | 58,280 | `41173b1` |')
s = s.replace('| Map | `map.html` | 131,150 | `0460a54` |', '| Map | `map.html` | 132,265 | `41173b1` |')
s = s.replace('| Now | `now.html` | 22,066 | `0460a54` |', '| Now | `now.html` | 22,054 | `41173b1` |')
assert s.count('| 159,899 字节 | 一轮一行，表体止于第 346 行 |') == 1
s = s.replace('| 159,899 字节 | 一轮一行，表体止于第 346 行 |', '| 161,217 字节 | 一轮一行，表体止于第 347 行 |')
assert s.count('| 153,602 字节，表行一百九十七条（含表头两行，数据 153–346') == 1
s = s.replace('| 153,602 字节，表行一百九十七条（含表头两行，数据 153–346',
              '| 154,960 字节，表行一百九十八条（含表头两行，数据 153–347')
assert s.count('表体止于第 346 行') == 1
s = s.replace('表体止于第 346 行', '表体止于第 347 行')
assert s.count('（87,743 字节）') == 1 and s.count('（60,080 字节）') == 1
s = s.replace('（87,743 字节）', '（89,451 字节）')
s = s.replace('（60,080 字节）', '（60,653 字节）')
out = s.rstrip('\n') + '\n\n' + RM_SITE + '\n\n' + RM_IDX + '\n'
assert out.endswith('到对账页去。\n')
assert out.count('450,533') == 1
assert out.count('`41173b1`') == 4
print('reading-map', 102991, '->', len(out.encode()),
      'site', len(RM_SITE.encode()), 'idx', len(RM_IDX.encode()))

# ---- site-nav-audit.md ----
t = NA.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 56836, len(t.encode())
assert t.count('| `index.html` | 57,567 | 16 | — |') == 1
t = t.replace('| `index.html` | 57,567 | 16 | — |', '| `index.html` | 58,280 | 16 | — |')
assert t.count('| `map.html` | 131,150 | 12 | — （') == 1
t = t.replace('| `map.html` | 131,150 | 12 | — （', '| `map.html` | 132,265 | 12 | — （')
assert t.count('R347 补第 346 行） |') == 1
t = t.replace('R347 补第 346 行） |', 'R347 补第 346 行，R348 补第 347 行） |')
assert t.count('| `now.html` | 22,066 | 11 | — （首页写作 `./`） |') == 1
t = t.replace('| `now.html` | 22,066 | 11 | — （首页写作 `./`） |', '| `now.html` | 22,054 | 11 | — （首页写作 `./`） |')
assert t.count('R346 复算 446,901。R347 复算 448,717。') == 1
t = t.replace('R346 复算 446,901。R347 复算 448,717。', 'R346 复算 446,901。R347 复算 448,717。R348 复算 450,533。')
to = t.rstrip('\n') + '\n\n' + NA_TAIL + '\n'
assert to.endswith('抛 IndexError。\n')
assert to.count('450,533') == 2, to.count('450,533')
assert to.count('58,280') == 2
print('site-nav-audit', 56836, '->', len(to.encode()), 'tail', len(NA_TAIL.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(out)
NA.write_text(to)
