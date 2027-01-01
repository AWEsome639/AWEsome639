# Round 364 index payload: index-tail + rounds/README
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RND = ROOT / 'docs' / 'rounds'

ROW_TAIL = (
    "| 361 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/publish-checks.md`、"
    "`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、"
    "`docs/rounds/sums-audit.md`、`docs/rounds/round-363.md` | "
    "这一轮不接新行，专补上一轮欠下的三笔台账：核对单 108,846 → 110,463（接 `### Round 361` 与 "
    "`### Round 362` 两段）、短链总账 67,741 → 68,352（时点句到 Round 361、合计到 472,816、"
    "§一 三行换值、尾段接两轮）、阅读地图 110,137 → 110,802（时点句全角括号到 Round 361、"
    "页表三行短号换 `709b9f6`）、导航审计 63,944 → 64,677（三页字节三行、`map.html` 链尾补一句、"
    "复算长段尾添两节、§五 插两条）、对账页 6,015 → 6,088（表体 R360 行后插 `| R362 |` 一行，"
    "不往文件尾追加）。两支载荷 `c571c76`、`4458832` 加一支 runner `9fcca90`，五文件一笔落库 "
    "`5451570`；末者建档 3,436（`6414c3d`）。新的拼法是两个载荷先各自推上、再推一支 runner 顺序跑"
    "两个脚本、五文件一次 add 一次 push，避开两支 runner 同分支 push 的非快进竞争。 |"
)

ROW_MAIN = (
    "| 361 | 2027-01-02 | [round-363.md](round-363.md) | "
    "台账 A、B 与对账三样一次补齐：核对单 108,846 → 110,463、短链总账 67,741 → 68,352、"
    "阅读地图 110,137 → 110,802、导航审计 63,944 → 64,677、对账页 6,015 → 6,088 | "
    "两支载荷加一支 runner，五文件一笔落库；十六页合计仍 472,816（本轮站点未动） | "
    "`c571c76` `4458832` `9fcca90` `5451570` `6414c3d` |"
)

OLD_COUNT = 'Round 36 到 Round 359，共三百二十五份'
NEW_COUNT = 'Round 36 到 Round 360，共三百二十六份'

# --- index-tail -------------------------------------------------------
it = RND / 'index-tail.md'
A = it.read_text().split('\n')
assert A[219].startswith('| 360 | '), A[219][:20]
assert A[220] == '', repr(A[220][:20])
A = A[:220] + [ROW_TAIL] + A[220:]
a_new = '\n'.join(A)
it.write_text(a_new)

# --- rounds/README ----------------------------------------------------
rm = RND / 'README.md'
B = rm.read_text().split('\n')
assert B[346].startswith('| 360 | 2027-01-01 |'), B[346][:30]
assert B[347] == '', repr(B[347][:20])
B = B[:347] + [ROW_MAIN] + B[347:]
b_new = '\n'.join(B)
assert b_new.count(OLD_COUNT) == 1, b_new.count(OLD_COUNT)
b_new = b_new.replace(OLD_COUNT, NEW_COUNT)
rm.write_text(b_new)

print('index-tail', '->', len(a_new.encode()))
print('rounds/README', '->', len(b_new.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
