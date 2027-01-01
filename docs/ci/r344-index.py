import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

ROW = ('| 343 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
       '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
       '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-343.md`、'
       '`docs/rounds/sums-audit.md` | 索引两页接上第 342 行（补记页表行一百九十三 → 一百九十四条、'
       '主索引份数句推到 Round 343 / 三百零八份）；站点三页一笔：map 补第 342 行、到 126,759，'
       '两段表后句一起推到 342 与 341，now 四卡换 342–339、台账句到 `round-342.md` / 三百零七份 / '
       '一百九十三条 / 148,409 字节 / 第 342 行、到 22,125，首页 `Latest` 补 R342 一段、到 54,907；'
       '四份描述型台账按现量口径收口到 441,725；末者建档 3,421，另在对账页表末补 R343 一行。'
       '这一轮有两处新鲜的坑：一是载荷 `content` 里误留了一串占位符，落成十一字节的空壳，'
       '同路径再补一笔正文才修好；二是字面全角空格，本机写真字符、推上去的版里写成 \\u3000 转义，'
       '干跑数与本地全等，可落盘文件比本机短三十七字节，只好将推送版取回、在干净克隆上重跑一遍再挂 runner。')

TROW = ('| 343 | 2027-01-01 | [round-343.md](round-343.md) | 索引两页接上第 342 行：'
        '补记页 147,280 → 148,409、主索引 153,952 → 155,099、份数句到三百零七份 | '
        '站点三页一笔：map 125,661 → 126,759、now 22,139 → 22,125、index 54,176 → 54,907；'
        '四份台账 80,783 / 57,526 / 100,396 / 54,186；十六页合计 441,725（现量口径） | '
        '`457bc8c` `1b11e62` `0eb174c` `f75f145` `abf4621` `456ee55` |')

SEG = (' Round 343 六笔数据、两仓：索引两页接上第 342 行、到 148,409 与 155,099（`457bc8c`），'
       '份数句到三百零八份；站点三页一笔到 126,759 / 22,125 / 54,907（`1b11e62`），'
       'map 补第 342 行、两段表后句一起推到 342 与 341，now 四卡换 342–339；'
       '四份描述型台账按现量口径分两支收口到 441,725（`0eb174c` / `f75f145`），'
       '建档 3,421（`abf4621`），另在对账页表末补 R343 一行（`456ee55`）。'
       '另记：载荷 `content` 里留了一串占位符，落成十一字节的空壳，同路径补一笔正文才修好；'
       '字面全角空格被键入通道留成转义写法，干跑数与本地全等而落盘短三十七字节，'
       '须将推送版取回、在干净克隆上重跑一遍；now 台账句两个九字词同长、字节不变，'
       '22,139 → 22,125 的净短全由换卡出。')

s = TAIL.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 148409, len(s.encode())
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| 342 | 站点 ')]
assert len(i) == 1, i
j = i[0]
assert L[j + 1] == ''
assert L[j + 2].startswith('> 订正（Round 284）')
assert s.count('| 343 |') == 0
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| 343 |') == 1, out.count('| 343 |')
assert out.count('441,725') == 1
assert out.endswith('\n')
print('index-tail', 148409, '->', len(out.encode()), 'row', len(ROW.encode()))

t = IDX.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 155099, len(t.encode())
N = t.split('\n')
old = 'Round 36 到 Round 342，共三百零七份'
assert N[18].count(old) == 1
N[18] = N[18].replace(old, 'Round 36 到 Round 343，共三百零八份')
assert N[18].count('Round 36 到 Round 343，共三百零八份') == 1
assert N[18].count('（`456ee55`）') == 0
assert N[18].endswith('靠页面总账对回去。')
N[18] = N[18] + SEG
assert N[18].count('（`456ee55`）') == 1
assert N[328].startswith('| 342 | 2027-01-01 |')
assert len(N[328].encode()) == 429
assert N[329] == ''
assert t.count('[round-343.md]') == 0
N.insert(329, TROW)
out2 = '\n'.join(N)
assert out2.count('| 343 | 2027-01-01 |') == 1
assert out2.count('三百零八份') == 2
assert out2.count('441,725') == 2
assert out2.endswith('\n')
print('rounds/README', 155099, '->', len(out2.encode()), 'row', len(TROW.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(out)
IDX.write_text(out2)
