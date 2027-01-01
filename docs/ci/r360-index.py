import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW_TAIL = ('| 359 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
            '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
            '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-359.md`、`docs/rounds/sums-audit.md` | '
            '索引两页接上第 358 行（补记页表行二百零六 → 二百零七条、主索引份数句到「Round 36 到 Round 357，共三百二十三份」）；'
            '站点三页一笔：map 补第 358 行、到 144,296，两段表后句一起推到 358 与 357，'
            'now 四卡换 358–355、台账句到 `round-358.md` / 三百二十三份 / 二百零九条 / 十六万八千三百八十六字节 / 第 358 行、到 21,809，'
            '首页 `Latest` 补 R358 一段、到 65,134；四份描述型台账按现量口径收口到 469,173；'
            '末者建档 5,161，另在对账页表体补 R358 与 R359 两行。'
            '这一轮三处坑都在通道与位置：索引与站点载荷内联时各漏抄三行注释、`cmp` 差而行为等价，用落库版本跑 `DRY=1` 复核对上；'
            '对账页的上一轮行曾被追加到文件尾、表体在 R357 处断格，这一轮改在表体插两行、尾行留着不删；'
            '`231,239` 在短链总账只住一枚，导航审计里三页字节各住两枚。 |')

SEG_359 = (' Round 359 六笔数据、两仓：索引两页接上第 358 行、到 168,386 与 175,021（`d2554d7`），份数句到三百二十三份；'
           '站点三页一笔到 144,296 / 21,809 / 65,134（`14c94df`），map 补第 358 行、两段表后句一起推到 358 与 357，now 四卡换 358–355；'
           '四份描述型台账按现量口径分两支收口到 469,173（`94c0a1e` / `2638364`），建档 5,161（`137c50d` 经 `98fec44` 修正），'
           '另在对账页表体补 R358 与 R359 两行（`8086857`）。'
           '另记：这一轮三处都不在内容上——索引与站点载荷内联各漏抄三行注释、`cmp` 差而行为等价；'
           '对账页上一轮行被 `rstrip` 追加到文件尾、表体在 R357 处断格，改在表体插两行、尾行留档；'
           '`231,239` 在短链总账只一枚、导航审计三页字节各两枚。')

ROW_MAIN = ('| 359 | 2027-01-01 | [round-359.md](round-359.md) | '
            '索引两页接上第 358 行：补记页 167,243 → 168,386、主索引 173,688 → 175,021、份数句到三百二十三份 | '
            '站点三页一笔：map 143,163 → 144,296、now 21,862 → 21,809、index 64,365 → 65,134；'
            '四份台账 107,192 / 67,089 / 109,460 / 63,464；十六页合计 469,173（现量口径） | '
            '`d2554d7` `14c94df` `94c0a1e` `2638364` `98fec44` `8086857` |')

# --- index-tail.md
s = TAIL.read_text()
b0 = len(s.encode())
L = s.split('\n')
assert L[217].startswith('| 358 |'), repr(L[217][:20])
assert L[218] == '', repr(L[218][:20])
assert s.count('| 359 |') == 0
L.insert(218, ROW_TAIL)
new = '\n'.join(L)
assert new.count('| 359 |') == 1
assert len(new.encode()) == 168386 + len(ROW_TAIL.encode()) + 1
TAIL.write_text(new)

# --- rounds/README.md
s2 = MAIN.read_text()
b2 = len(s2.encode())
M = s2.split('\n')
assert 'Round 36 到 Round 357，共三百二十三份' in M[18]
assert M[18].count('三百二十三份') == 1
assert M[344].startswith('| 358 |'), repr(M[344][:20])
assert M[345] == ''
assert s2.count('| 359 |') == 0
M[18] = M[18].replace('Round 36 到 Round 357，共三百二十三份', 'Round 36 到 Round 358，共三百二十四份') + SEG_359
M.insert(345, ROW_MAIN)
new2 = '\n'.join(M)
assert new2.count('| 359 |') == 1
assert new2.count('三百二十四份') == 1, new2.count('三百二十四份')
MAIN.write_text(new2)

print('index-tail', b0, '->', len(new.encode()), 'delta', len(new.encode()) - b0)
print('README    ', b2, '->', len(new2.encode()), 'delta', len(new2.encode()) - b2)
print('row_tail', len(ROW_TAIL.encode()), 'seg', len(SEG_359.encode()), 'row_main', len(ROW_MAIN.encode()))
if os.environ.get('DRY'):
    sys.exit(0)
