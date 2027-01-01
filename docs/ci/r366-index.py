# Round 366 index payload: index-tail + rounds/README
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RND = ROOT / 'docs' / 'rounds'

ROW_TAIL = (
    "| 362 | 站点 `map.html`、`now.html`、`index.html`；主页 `docs/ci/r365-ledger-a.py`、"
    "`docs/ci/r365-ledger-b.py`、`.github/workflows/r365-ledgers.yml`、`docs/publish-checks.md`、"
    "`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、"
    "`docs/rounds/sums-audit.md`、`docs/rounds/round-364.md`、`docs/rounds/round-365.md` | "
    "这一轮将 R363 欠下的三笔台账一次推到 R364 现量：核对单 110,463 → 112,202（接 `### Round 363` "
    "与 `### Round 364` 两段）、短链总账 68,352 → 69,034（时点句到 Round 364、合计到 473,966、"
    "§一 三行换值、尾段接两轮）、阅读地图 110,802 → 111,390（页表三行短号换 `7f5378b`、"
    "台账字节句到 112,202 / 69,034）、导航审计 64,677 → 65,360（三页字节三行、`map.html` 链尾补"
    "「R364 补第 361 行」、复算段尾添两节、§五 插两条）、对账页 6,088 → 6,161（表体 R362 行后插 "
    "`| R364 |` 一行，不往文件尾追加）。两支载荷 `605111f`、`3784789` 加一支 runner `6422669`，"
    "五文件一笔落库 `bbaaebe`；另订正 `round-364.md` 三处估数（`7b9cac4`，3,885），末者建档 3,190"
    "（`4f6cc6a`）。索引与站点两笔落到下一轮，`docs/rounds/` 到三百三十份。 |"
)

ROW_MAIN = (
    "| 362 | 2027-01-02 | [round-365.md](round-365.md) | "
    "将 R363 欠下的三笔台账一次推到 R364 现量：核对单 110,463 → 112,202、短链总账 68,352 → 69,034、"
    "阅读地图 110,802 → 111,390、导航审计 64,677 → 65,360、对账页 6,088 → 6,161 | "
    "一支 runner 顺序跑两支载荷、五文件一笔落库；另订正 `round-364.md` 三处估数为真数；"
    "十六页合计仍 473,966（本轮站点未动） | "
    "`605111f` `3784789` `6422669` `bbaaebe` `7b9cac4` `4f6cc6a` |"
)

OLD_COUNT = 'Round 36 到 Round 360，共三百二十六份'
NEW_COUNT = 'Round 36 到 Round 361，共三百二十七份'

# --- index-tail -------------------------------------------------------
it = RND / 'index-tail.md'
A = it.read_text().split('\n')
assert A[220].startswith('| 361 | '), A[220][:20]
assert A[221] == '', repr(A[221][:20])
A = A[:221] + [ROW_TAIL] + A[221:]
a_new = '\n'.join(A)
it.write_text(a_new)

# --- rounds/README ----------------------------------------------------
rm = RND / 'README.md'
B = rm.read_text().split('\n')
assert B[347].startswith('| 361 | 2027-01-02 |'), B[347][:30]
assert B[348] == '', repr(B[348][:20])
B = B[:348] + [ROW_MAIN] + B[348:]
b_new = '\n'.join(B)
assert b_new.count(OLD_COUNT) == 1, b_new.count(OLD_COUNT)
b_new = b_new.replace(OLD_COUNT, NEW_COUNT)
rm.write_text(b_new)

print('index-tail', '->', len(a_new.encode()))
print('rounds/README', '->', len(b_new.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
