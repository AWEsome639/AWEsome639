"""Round 385 · 索引两页接上第 380、381 两行（记 Round 383、Round 384）。

补记页与主索引各插两行，位置在旧第 379 行之后、表后空行之前；份数句随行号推到 381。
字节一律用 len(s.encode())，改前先存再写盘。
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / "docs/rounds/index-tail.md"
IDX = ROOT / "docs/rounds/README.md"

a_old_bytes = len(TAIL.read_bytes())
b_old_bytes = len(IDX.read_bytes())

A = TAIL.read_text().split("\n")
B = IDX.read_text().split("\n")

ROW380 = (
    "| 380 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r383-index.py`、"
    "`docs/ci/r383-site.py`、`.github/workflows/r383-index.yml`、`.github/workflows/r383-site.yml`、"
    "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-383.md` | "
    "这一轮将 R381、R382 两轮欠下的索引与站点补齐、末者建档：索引两页接上第 378、379 行，"
    "补记页 187,609 → 189,470、主索引 184,817 → 185,770、份数句到三百四十四份；"
    "站点三页到 155,130 / 21,640 / 72,486，`map.html` 补第 377、378 行、"
    "表后句首句数字与链尾一并推到第 378 行，`now.html` 四卡换 382–379、"
    "台账句到 `round-382.md` / 三百四十六份 / 第 379 行，`index.html` 的 `Latest` 续 R381、R382 两段 | "
    "两支载荷 `19e45c3`、`5c85fc6` 各挂一支 runner `722ef2f`、`4e026e4`，"
    "索引数据 `681bd37`、站点数据 `1c1ca8f`；建档 2,810（`b680158`）；"
    "十六页合计 485,265 → 487,190。 |"
)

ROW381 = (
    "| 381 | 主页 `docs/ci/r384-ledger-a.py`、`docs/ci/r384-ledger-b.py`、"
    "`.github/workflows/r384-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-384.md` | "
    "这一轮将五份描述型台账从 R381 截面一步推到 R383，站点正文一个字节未动："
    "核对单 124,678 → 126,433、短链总账 75,009 → 75,656、阅读地图 117,543 → 118,149、"
    "导航审计 71,209 → 72,058、对账页 6,818 → 6,891，另将阅读地图时点句、页表三行短号 `1c1ca8f`、"
    "五层表两行与落点行一并推到现量 | "
    "两支载荷 `552a44c` 一笔两文件加一支 runner `b455772`，五文件一笔落库 `1639415`；"
    "建档 2,969（`afbc8ee`），`docs/rounds/` 到三百四十九份；十六页合计仍 487,190。 |"
)

ROW380_RD = (
    "| 380 | 2027-01-02 | [round-383.md](round-383.md) | "
    "将 R381、R382 欠下的索引与站点两笔补齐：索引两页 187,609 / 184,817 → 189,470 / 185,770、"
    "份数句到三百四十四份；站点三页 153,799 / 21,664 / 71,868 → 155,130 / 21,640 / 72,486，"
    "`map.html` 补第 377、378 行并续链尾、`now.html` 四卡换 382–379、`index.html` 续 R381 与 R382 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`681bd37` / `1c1ca8f`）；建档 2,810（`b680158`）；"
    "十六页合计 485,265 → 487,190 |"
)

ROW381_RD = (
    "| 381 | 2027-01-02 | [round-384.md](round-384.md) | "
    "将五份描述型台账从 R381 截面一步推到 R383：核对单 124,678 → 126,433、"
    "短链总账 75,009 → 75,656、阅读地图 117,543 → 118,149、导航审计 71,209 → 72,058、"
    "对账页 6,818 → 6,891 | 两支载荷加一支 runner，五文件一笔落库（`1639415`）；"
    "建档 2,969（`afbc8ee`）；站点正文未动，十六页合计仍 487,190 |"
)

COUNT_OLD = "Round 36 到 Round 378，共三百四十四份"
COUNT_NEW = "Round 36 到 Round 380，共三百四十六份"

# 补记页：旧第 379 行在后，其后是空行与订正条
k = next(i for i, l in enumerate(A) if l.startswith("| 379 |"))
assert A[k].startswith("| 379 | 主页 `docs/ci/r382-ledger-a.py`"), A[k][:60]
assert A[k + 1] == ""
assert A[k + 2].startswith("> 订正（Round 284）"), A[k + 2][:40]
assert sum(1 for l in A if l.startswith("| ")) == 230, sum(1 for l in A if l.startswith("| "))
assert sum(1 for l in A if l.startswith("| ") and l.split("|")[1].strip().isdigit()) == 227

# 主索引：旧第 379 行在后，其后是空行与图片块
j = next(i for i, l in enumerate(B) if l.startswith("| 379 |"))
assert B[j].startswith("| 379 | 2027-01-02 | [round-382.md]"), B[j][:60]
assert B[j + 1] == ""
assert B[j + 2].startswith("<p align"), B[j + 2][:40]
assert sum(1 for l in B if COUNT_OLD in l) == 1, sum(1 for l in B if COUNT_OLD in l)

A[k + 1:k + 1] = [ROW380, ROW381]
B[j + 1:j + 1] = [ROW380_RD, ROW381_RD]
B = [l.replace(COUNT_OLD, COUNT_NEW) if COUNT_OLD in l else l for l in B]

ta = "\n".join(A)
ib = "\n".join(B)
assert len(COUNT_NEW.encode()) == len(COUNT_OLD.encode()), "份数句两侧应等长"
assert ta.endswith("。\n") and not ta.endswith("\n\n")
assert ib.endswith(">\n") and not ib.endswith("\n\n")

a_new_bytes = len(ta.encode())
b_new_bytes = len(ib.encode())
print("index-tail.md %d -> %d (+%d)" % (a_old_bytes, a_new_bytes, a_new_bytes - a_old_bytes))
print("README.md    %d -> %d (+%d)" % (b_old_bytes, b_new_bytes, b_new_bytes - b_old_bytes))
print("row380 %d  row381 %d" % (len(ROW380.encode()), len(ROW381.encode())))
print("row380RD %d  row381RD %d" % (len(ROW380_RD.encode()), len(ROW381_RD.encode())))
print("rows %d  份数句侧长 %d" % (sum(1 for l in A if l.startswith("| ") and l.split("|")[1].strip().isdigit()), len(COUNT_NEW.encode())))

TAIL.write_text(ta)
IDX.write_text(ib)
