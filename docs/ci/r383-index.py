"""Round 383 · 索引两页接上第 378、379 两行（记 Round 381、Round 382）。

补记页与主索引各插两行，位置在旧第 377 行之后、表后空行之前；份数句随行号推到 379。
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

ROW378 = (
    "| 378 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r381-index.py`、"
    "`docs/ci/r381-site.py`、`.github/workflows/r381-index.yml`、`.github/workflows/r381-site.yml`、"
    "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-381.md` | "
    "这一轮将 R379、R380 两轮欠下的索引与站点补齐、末者建档：索引两页接上第 376、377 行，"
    "补记页 185,805 → 187,609、主索引 183,863 → 184,817、份数句到三百四十二份；"
    "站点三页到 153,799 / 21,664 / 71,868，`map.html` 补第 375、376 行、"
    "表后句首句数字与链尾一并推到第 376 行，`now.html` 四卡换 380–377、"
    "台账句到 `round-380.md` / 三百四十四份 / 第 377 行，`index.html` 的 `Latest` 续 R379、R380 两段 | "
    "两支载荷 `269d6e7`、`033e2a7` 各挂一支 runner `acb398d`、`862274e`，"
    "索引数据 `ac86a0e`、站点数据 `4729689`；建档 2,628（`6524733`）→ 追一笔 2,660（`61bce4c`）；"
    "十六页合计 483,287 → 485,265。 |"
)

ROW379 = (
    "| 379 | 主页 `docs/ci/r382-ledger-a.py`、`docs/ci/r382-ledger-b.py`、"
    "`.github/workflows/r382-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-382.md` | "
    "这一轮将五份描述型台账从 R379 截面一步推到 R381，站点正文一个字节未动："
    "核对单 123,110 → 124,678、短链总账 74,302 → 75,009、阅读地图 116,934 → 117,543、"
    "导航审计 70,363 → 71,209、对账页 6,745 → 6,818，另将阅读地图时点句、页表三行短号 `4729689`、"
    "五层表两行与落点行一并推到现量 | "
    "两支载荷 `46aa70d`、`beeb2cd` 加一支 runner `2cc4724`，五文件一笔落库 `010e7e1`；"
    "建档 2,363（`f988d4`），`docs/rounds/` 到三百四十七份；十六页合计仍 485,265。 |"
)

ROW378_RD = (
    "| 378 | 2027-01-02 | [round-381.md](round-381.md) | "
    "将 R379、R380 欠下的索引与站点两笔补齐：索引两页 185,805 / 183,863 → 187,609 / 184,817、"
    "份数句到三百四十二份；站点三页 152,494 / 21,610 / 71,249 → 153,799 / 21,664 / 71,868，"
    "`map.html` 补第 375、376 行并续链尾、`now.html` 四卡换 380–377、`index.html` 续 R379 与 R380 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`ac86a0e` / `4729689`）；建档 2,660（`61bce4c`）；"
    "十六页合计 483,287 → 485,265 |"
)

ROW379_RD = (
    "| 379 | 2027-01-02 | [round-382.md](round-382.md) | "
    "将五份描述型台账从 R379 截面一步推到 R381：核对单 123,110 → 124,678、"
    "短链总账 74,302 → 75,009、阅读地图 116,934 → 117,543、导航审计 70,363 → 71,209、"
    "对账页 6,745 → 6,818 | 两支载荷加一支 runner，五文件一笔落库（`010e7e1`）；"
    "建档 2,363（`f988d4`）；站点正文未动，十六页合计仍 485,265 |"
)

COUNT_OLD = "Round 36 到 Round 376，共三百四十二份"
COUNT_NEW = "Round 36 到 Round 378，共三百四十四份"

# 补记页：旧第 377 行在后，其后是空行与订正条
k = next(i for i, l in enumerate(A) if l.startswith("| 377 |"))
assert A[k].startswith("| 377 | 主页 `docs/ci/r380-ledger-a.py`"), A[k][:60]
assert A[k + 1] == ""
assert A[k + 2].startswith("> 订正（Round 284）"), A[k + 2][:40]
assert sum(1 for l in A if l.startswith("| ")) == 228, sum(1 for l in A if l.startswith("| "))

# 主索引：旧第 377 行在后，其后是空行与图片块
j = next(i for i, l in enumerate(B) if l.startswith("| 377 |"))
assert B[j].startswith("| 377 | 2027-01-02 | [round-380.md]"), B[j][:60]
assert B[j + 1] == ""
assert B[j + 2].startswith("<p align"), B[j + 2][:40]
assert sum(1 for l in B if COUNT_OLD in l) == 1, sum(1 for l in B if COUNT_OLD in l)

A[k + 1:k + 1] = [ROW378, ROW379]
B[j + 1:j + 1] = [ROW378_RD, ROW379_RD]
B = [l.replace(COUNT_OLD, COUNT_NEW) if COUNT_OLD in l else l for l in B]

ta = "\n".join(A)
ib = "\n".join(B)
assert len(COUNT_NEW.encode()) == len(COUNT_OLD.encode()), "份数句两侧应等长"

a_new_bytes = len(ta.encode())
b_new_bytes = len(ib.encode())
print("index-tail.md %d -> %d (+%d)" % (a_old_bytes, a_new_bytes, a_new_bytes - a_old_bytes))
print("README.md    %d -> %d (+%d)" % (b_old_bytes, b_new_bytes, b_new_bytes - b_old_bytes))
print("row378 %d  row379 %d" % (len(ROW378.encode()), len(ROW379.encode())))
print("row378RD %d  row379RD %d" % (len(ROW378_RD.encode()), len(ROW379_RD.encode())))

TAIL.write_text(ta)
IDX.write_text(ib)
