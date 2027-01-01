# Round 363 ledger A: publish-checks + shortlink-inventory
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DOCS = ROOT / 'docs'

PUB_NEW = """
### Round 361

这一轮的第一件事是补 R360 卡住的三笔，第二件才是接自己。站点三页 `6a3eaaf` 是 `paths` 修正后第一次真正落地：`map.html` 145,458、`now.html` 21,809、`index.html` 65,925，三页合计 233,192，与 R360 干跑值逐字相同。索引两页 `f7a64c1`：补记页 169,656、主索引 176,277。随后台账 A `794aff6`（本页到 108,846、短链总账到 67,741），台账 B `68ef9e1`（阅读地图到 110,137、导航审计到 63,944、对账页到 6,015）。

### Round 362

站点三页 `709b9f6`：`map.html` 145,458 → 146,677（第 360 行 1,150 字节，两段表后句一起推到 360 与 359），`now.html` 21,809 → 21,930（新卡 606 字节，挤掉第 356 张 485，台账句改到 `round-361` / 三百二十六份 / 二百零八条 / 171,103 字节 / 第 360 行），`index.html` 65,925 → 66,275（`Latest` 续 R360 段 350 字节）；三页合计 233,192 → 234,882。索引两页 `6e7b6bf`：补记页 169,656 → 171,103（第 360 行 1,446 字节，表行二百零七 → 二百零八条），主索引 176,277 → 176,712（表体第 360 行 434 字节、份数句到「Round 36 到 Round 359，共三百二十五份」）。这一轮两支 runner 一推即跑，七十五至八十五秒内出数据提交，`cmp` 与干跑全等。

结构数照旧现量：`map.html` 行首 `<tr><td>` 247 → 248、子串 371 → 372，`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 360–357；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：471,126 → 472,816。
"""

SL_TAIL = (
    "Round 361 与 Round 362 两笔站点落地后合到 472,816："
    "`map.html` 接上第 360 行（新行 1,150 字节，两段表后句一起推到 360 与 359），到 146,677；"
    "`now.html` 四卡换 360–357（新卡 606 字节，挤掉的第 356 张 485，台账句由 485 到 512），到 21,930；"
    "`index.html` 的 `Latest` 续 R360 段 350 字节，到 66,275。三页合计 233,192 → 234,882，"
    "十六页 471,126 → 472,816。图床短链这一轮无增减，仍二百六十七处、逐页相加二百三十二、"
    "去重一百七十一个；页面里的外链皆为三十天签名票据，到期需替换。"
)

p = DOCS / 'publish-checks.md'
s = p.read_text()
old_pub = '十六页合计按现量相加：469,173 → 471,126。'
assert s.count(old_pub) == 1, s.count(old_pub)
s2 = s.rstrip('\n') + '\n\n' + PUB_NEW.strip('\n') + '\n'

q = DOCS / 'shortlink-inventory.md'
t = q.read_text()
subs = [
    ('时点：Round 360（2027-01-01）。', '时点：Round 361（2027-01-01）。'),
    ('页面合计 471,126 字节', '页面合计 472,816 字节'),
    ('| `map.html` | 145,458 | 24 | 22 |', '| `map.html` | 146,677 | 24 | 22 |'),
    ('| `now.html` | 21,809 | 26 | 24 |', '| `now.html` | 21,930 | 26 | 24 |'),
    ('| `index.html` | 65,925 | 19 | 18 |', '| `index.html` | 66,275 | 19 | 18 |'),
]
for a, b in subs:
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
L = t.split('\n')
assert L[-1] == '' and L[-2] == '', L[-3:]
t2 = '\n'.join(L[:-2]).rstrip('\n') + '\n\n' + SL_TAIL + '\n\n'

p.write_text(s2)
q.write_text(t2)
print('publish-checks', len(s.encode()), '->', len(s2.encode()))
print('shortlink', len(t.encode()), '->', len(t2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
