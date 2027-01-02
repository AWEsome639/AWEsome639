from pathlib import Path
import hashlib, sys
NL = chr(10)
ROOT = Path(__file__).resolve().parents[2]
FINAL = {'pc': 202133, 'sli': 94334, 'rm': 135929, 'sna': 97216, 'sa': 9154}
TOTAL = 538766
DIFF = 4849
IN = {'docs/publish-checks.md': (199212, '4929e2c2cbb8'), 'docs/shortlink-inventory.md': (93648, '2f8ec8ad11d0')}
OUT = {'docs/publish-checks.md': 202133, 'docs/shortlink-inventory.md': 94334}

def num(n):
    return format(n, ',')

def load(rel):
    p = ROOT / rel
    b = p.read_bytes()
    size, sha = IN[rel]
    got = hashlib.sha1(b).hexdigest()[:12]
    if len(b) != size or got != sha:
        print('IN mismatch', rel, len(b), got)
        sys.exit(1)
    return b.decode()

def put(rel, text):
    b = text.encode()
    if len(b) != OUT[rel]:
        print('OUT mismatch', rel, len(b), 'expected', OUT[rel])
        sys.exit(1)
    (ROOT / rel).write_bytes(b)
    print('wrote', rel, len(b))

def build_pc(text):
    a = text.split(NL)
    p1 = '索引两页 `cdde548`（载荷 `3802438`：`docs/ci/r443-index.py` 与 runner `.github/workflows/r443-index.yml` 同笔，`paths` 指 runner 自身路径）：`docs/rounds/index-tail.md` 242,594 → 244,281（+1,687，326 → 328 元素，接第 438、439 两行各 856 与 829 字节、两枚换行共 2 字节）；`docs/rounds/README.md` 216,348 → 217,424（+1,076，表体补 550 与 524 两行、两枚换行 2 字节，份数句那行 40,689 一字未涨，「共四百零二份」等宽换「共四百零四份」）。'
    p2 = '站点三页 `c4a194b`（载荷 `b2b0447`，runner `.github/workflows/r443-site.yml` 与载荷同笔）：`map.html` 195,367 → 196,802（第 437、438 两行 647 与 718 字节、两枚换行 2 字节，表后句与链尾那一行 6,010 → 6,078 净涨 68，四者相加 1,435）；`now.html` 21,765 → 21,768，净涨 3：四张卡进 442 与 441 两张（465 与 482），退掉 440 与 439 两张（465 与 482），进出两两相等、卡片一分未动，差全落在台账句 406 → 409 那三字节；`index.html` 92,067 → 92,766（+699，`Latest` 段那一行 74,444 → 75,143，尾部「第 440 轮」那行 133 字节等宽换 442）。'
    p3 = '另记三处：一是 `now.html` 的净差这已是第三次落在个位数（R441 净 0、R443 净 3），进出的四张卡字节两两相等，差只出在台账句那一句上，核这一页得连台账句一起读，只看 `ls-tree` 的字节会以为它一动不动；二是索引两页这轮的份数句恰好等宽——「四百零二份」换「四百零四份」一字不涨，README 的 +1,076 全由表体两行 550 与 524 加两枚换行构成，若照 R441 那样先给份数句留六字节，终值会多算六；三是 `map.html` 这轮的 1,435 与 R441 的 1,428 只差七字节，两行 647 与 718 对 641 与 717、链尾都各续 68，同一条算式走了第三遍，能证的仍只有 sha1 与逐字 diff。'
    p4 = '结构数照旧现量：`map.html` 的 `<tr><td>` 448 → 450（行首 324 → 326、六空格缩进 124 未变），「表已排到第」仍只一处、落点由第 615 行到第 617 行，`<table` 与 `</table>` 各 4 枚，末个 `</table>` 由第 614 行下移到第 616 行；`now.html` 卡片仍四张，序为 442–439，元素数 227 未变；`index.html` 元素数 328 未变；十六页的页面数与短链处数这一轮一枚没动，仍是 267 / 232 / 171。'
    p5 = ('十六页合计按现量相加：547,133 → 549,270（三页 309,199 → 311,336，净涨 2,137：`map.html` 1,435、`now.html` 3、`index.html` 699；其余十三页一字未动）。五份描述型台账随本笔一起到 '
          + num(TOTAL) + ' 字节（核对单 ' + num(FINAL['pc']) + '、短链总账 ' + num(FINAL['sli']) + '、阅读地图 ' + num(FINAL['rm']) + '、导航审计 ' + num(FINAL['sna']) + '、对账页 ' + num(FINAL['sa']) + '），比上一笔的 533,917 长出 ' + num(DIFF) + ' 字节；这一笔仍是短链与核对单同支先落、其余三份另一支随后，两轮之间的账才对得上。')
    if not a[1041].startswith('十六页合计按现量相加：545,006') or a[1042] != '' or a[1043] != '':
        print('pc anchor mismatch', a[1041][:30])
        sys.exit(1)
    block = ['### Round 443', '', p1, '', p2, '', p3, '', p4, '', p5]
    return NL.join(a[:1043] + block + a[1043:])

def build_sli(text):
    a = text.split(NL)
    if not a[2].startswith('时点：Round 441（2027-01-02）。') or '页面合计 547,133 字节' not in a[2]:
        print('sli head mismatch', a[2][:40])
        sys.exit(1)
    a[2] = a[2].replace('Round 441（2027-01-02）', 'Round 443（2027-01-02）').replace('页面合计 547,133 字节', '页面合计 549,270 字节')
    b = ('- Round 443 索引与站点两笔先后落地后合到 549,270（索引 `cdde548`、站点 `c4a194b`）：`map.html` 接上第 437、438 两行（647 与 718 字节）到 196,802，表后句句首推到「第 438 行」、链尾多续 68 字节，那一行整行 6,010 → 6,078；`now.html` 四张卡进 442 与 441 两张（465 与 482）又退掉 440 与 439 两张（465 与 482），进出的字节正好两两相等，卡片一分未动、台账句长三字节，整页 +3 到 21,768；`index.html` 的 `Latest` 段一行 74,444 长到 75,143，尾部那一行 133 字节等宽换 442，整页 +699 到 92,766；十六页合计 547,133 → 549,270，三页 309,199 → 311,336。')
    if not a[313].startswith('- Round 441 索引与站点两笔先后落地后合到 547,133') or a[314] != '':
        print('sli tail mismatch', a[313][:30])
        sys.exit(1)
    return NL.join(a[:314] + [b] + a[314:])

put('docs/publish-checks.md', build_pc(load('docs/publish-checks.md')))
put('docs/shortlink-inventory.md', build_sli(load('docs/shortlink-inventory.md')))
print('A done')
