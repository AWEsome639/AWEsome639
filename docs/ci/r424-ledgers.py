#!/usr/bin/env python3
# Round 424 ledger pass: five descriptive ledgers to the round 423 cross-section.
# DRY=1 prints only; default writes the five files.
import hashlib
import os
import sys
from pathlib import Path

EXPECT_PC = 167476
EXPECT_INV = 87373
EXPECT_RM = 129182
EXPECT_NA = 88443
EXPECT_SU = 8351

ROOT = Path(__file__).resolve().parent
for _ in range(6):
    if (ROOT / "docs" / "publish-checks.md").exists():
        break
    ROOT = ROOT.parent
else:
    sys.exit("docs/ not found")

PC = "169,376"          # placeholder, width 7, filled in after pass one
TOTAL = "000,000"       # placeholder, width 7, filled in after pass two


def load(rel):
    return (ROOT / rel).read_text(encoding="utf-8").split("\n")


def dump(rel, lines):
    return "\n".join(lines).encode("utf-8")


def sha(b):
    return hashlib.sha1(b).hexdigest()


# ---------- shortlink-inventory.md ----------
I = load("docs/shortlink-inventory.md")
assert len("\n".join(I).encode()) == EXPECT_INV, len("\n".join(I).encode())
assert I[2].startswith("时点：Round 421（2027-01-02）。"), I[2][:40]
assert "页面合计 525,855 字节" in I[2]
assert I[10].startswith("| `map.html` | 181,061 | 24 | 22 |"), I[10]
assert I[13].startswith("| `now.html` | 21,897 | 26 | 24 |"), I[13]
assert I[15].startswith("| `index.html` | 84,963 | 19 | 18 |"), I[15]
assert I[300].startswith("- Round 421 索引与站点两笔先后落地后合到 525,855"), I[300][:40]
assert I[301] == "" and I[302] == ""

I[2] = I[2].replace("时点：Round 421", "时点：Round 423", 1).replace(
    "页面合计 525,855 字节", "页面合计 527,829 字节", 1)
assert "时点：Round 423" in I[2] and "页面合计 527,829 字节" in I[2]
I[10] = I[10].replace("181,061", "182,471", 1)
I[13] = I[13].replace("21,897", "21,772", 1)
I[15] = I[15].replace("84,963", "85,652", 1)
assert "182,471" in I[10] and "21,772" in I[13] and "85,652" in I[15]

INV_BULLET = (
    "- Round 423 索引与站点两笔先后落地后合到 527,829（索引 `620b412`、站点 `74d96b4`）："
    "`map.html` 接上第 417、418 两行（656 与 684 字节）到 182,471，表后句句首推到「第 418 行」、"
    "又在链尾前补一句 68 字节；`now.html` 四张卡进 422 与 421 两张（454 与 495），"
    "退掉 418 与 417 两张（576 与 495，合计 1,071），卡片净减 122、台账句短三字节，整页净减 125 到 21,772；"
    "`index.html` 的 `Latest` 段续 R421 与 R422 两段共 689 字节到 85,652；"
    "处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。"
)
I2 = I[:302] + [INV_BULLET, ""] + I[302:]
INV_OUT = dump("docs/shortlink-inventory.md", I2)
INV_BYTES = len(INV_OUT)

# ---------- reading-map.md ----------
R = load("docs/reading-map.md")
assert len("\n".join(R).encode()) == EXPECT_RM, len("\n".join(R).encode())
assert "（Round 421）" in R[4], R[4][:60]
assert R[12].startswith("| 首页 | `index.html` | 84,963 | `add2df1` |"), R[12][:60]
assert R[19].startswith("| Map | `map.html` | 181,061 | `add2df1` |"), R[19][:60]
assert R[20].startswith("| Now | `now.html` | 21,897 | `add2df1` |"), R[20][:60]
assert R[50].startswith("| 主索引 | 同仓 `docs/rounds/README.md` | 205,093 字节 | 一轮一行，表体止于第 416 行 |"), R[50]
assert R[51].startswith("| 补记 | 同仓 `docs/rounds/index-tail.md` | 225,382 字节，表行二百六十八条（含表头两行，数据 153–417"), R[51][:80]
assert R[52].startswith("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 416 行 |"), R[52]
assert "`docs/publish-checks.md`（167,476 字节）" in R[54] and "`docs/shortlink-inventory.md`（87,373 字节）" in R[54]
assert R[528].startswith("Round 419 索引与站点各一笔"), R[528][:40]
assert R[529].startswith("Round 421 索引与站点各一笔"), R[529][:40]
assert R[527] == "" and R[530] == "" and R[531] == "" and R[532] == ""

R[4] = R[4].replace("（Round 421）", "（Round 423）", 1)
R[12] = R[12].replace("84,963", "85,652", 1).replace("`add2df1`", "`74d96b4`", 1)
R[19] = R[19].replace("181,061", "182,471", 1).replace("`add2df1`", "`74d96b4`", 1)
R[20] = R[20].replace("21,897", "21,772", 1).replace("`add2df1`", "`74d96b4`", 1)
R[50] = R[50].replace("205,093 字节", "206,215 字节", 1).replace("第 416 行", "第 418 行", 1)
R[51] = R[51].replace("225,382 字节", "227,061 字节", 1).replace("表行二百六十八条", "表行二百七十条", 1).replace("数据 153–417", "数据 153–419", 1)
R[52] = R[52].replace("第 416 行", "第 418 行", 1)
R[54] = R[54].replace("（167,476 字节）", f"（{PC} 字节）", 1).replace("（87,373 字节）", f"（{INV_BYTES:,} 字节）", 1)
assert "`74d96b4`" in R[12] and "`74d96b4`" in R[19] and "`74d96b4`" in R[20]
assert "第 418 行" in R[50] and "第 418 行" in R[52]
assert "二百七十条" in R[51] and "153–419" in R[51]

RM_BULLET = (
    "Round 423 索引与站点各一笔（索引 `620b412`、站点 `74d96b4`）："
    "补记页 225,382 → 227,061、主索引 205,093 → 206,215，表体止于第 418 行、表行二百七十条，份数句到三百八十四份；"
    f"站点三页到 182,471 / 21,772 / 85,652，`map.html` 表后句推到「第 418 行」并补一句 68 字节，`now.html` 四卡换 422–419；"
    "十六页 527,829（三页 289,606）。这一笔同时将五份描述型台账推到 R423 截面，"
    f"其中核对单到 {PC}、短链总账到 {INV_BYTES:,}，另三份随本页同笔换值；"
    "尾段 R419 与 R421 两条原先贴着，本轮先补一行分隔，再按一笔一空行往后接。"
)
# insert a separator between R419 and R421, then the new bullet with its own separator
R2 = R[:529] + [""] + R[529:530] + ["", RM_BULLET] + R[530:]
RM_OUT = dump("docs/reading-map.md", R2)
RM_BYTES = len(RM_OUT)

# ---------- site-nav-audit.md ----------
N = load("docs/site-nav-audit.md")
assert len("\n".join(N).encode()) == EXPECT_NA, len("\n".join(N).encode())
assert N[55].endswith("R421 复算 525,855（三页净涨 2,017：`map.html` 1,410、`now.html` −82、`index.html` 689）。"), N[55][-90:]
assert N[274].startswith("Round 419 索引与站点两笔"), N[274][:40]
assert N[275].startswith("Round 421 索引与站点两笔"), N[275][:40]
assert N[273] == "" and N[276] == "" and N[277] == "" and N[278] == ""

N[55] = N[55] + "R423 复算 527,829（三页净涨 1,974：`map.html` 1,410、`now.html` −125、`index.html` 689）。"
NA_BULLET = (
    "Round 423 索引与站点两笔（索引 `620b412`、站点 `74d96b4`）："
    "`map.html` 接上第 417、418 两行（656 与 684 字节）到 182,471，`</table>` 随两行下移到第 596 行，"
    "表后句句首推到「第 418 行」，又在链尾前补一句 68 字节；"
    "`now.html` 四张卡进 422 与 421 两张（454 与 495），退掉 418 与 417 两张（576 与 495），"
    "卡片净减 122、台账句短三字节，整页净减 125 到 21,772；"
    "`index.html` 的 `Latest` 段续 R421 与 R422 两段共 689 字节到 85,652。"
    "这一笔仍是「先改句子、再插行」：先改第 597 行的句首与链尾，再从未个 `</table>` 的下标处插两行，"
    "末了回查新数字与 `count(表已排到第) == 1`；`index.html` 那行里 `round-420` 两枚另加「第 420 轮」一枚，"
    "三处一并换到 422、以 `== 2` 断言住，字节才不跟着动。"
)
N2 = N[:275] + [""] + N[275:276] + ["", NA_BULLET] + N[276:]
NA_OUT = dump("docs/site-nav-audit.md", N2)
NA_BYTES = len(NA_OUT)

# ---------- sums-audit.md ----------
S = load("docs/rounds/sums-audit.md")
assert len("\n".join(S).encode()) == EXPECT_SU, len("\n".join(S).encode())
assert S[89].startswith("| R421 | `add2df1` | 84,963 | 181,061 | 21,897 | 525,855 | 525,855 | 0 |"), S[89]
assert S[90] == ""
SU_ROW = "| R423 | `74d96b4` | 85,652 | 182,471 | 21,772 | 527,829 | 527,829 | 0 |"
S2 = S[:90] + [SU_ROW] + S[90:]
SU_OUT = dump("docs/rounds/sums-audit.md", S2)
SU_BYTES = len(SU_OUT)

# ---------- publish-checks.md ----------
P = load("docs/publish-checks.md")
assert len("\n".join(P).encode()) == EXPECT_PC, len("\n".join(P).encode())
assert P[912] == "### Round 421", P[912]
assert P[922].startswith("十六页合计按现量相加：523,838 → 525,855"), P[922][:60]
assert P[923] == "" and P[924] == "" and P[925] == ""

HEAD = "### Round 423"
P1 = (
    "索引两页 `620b412`（载荷 `91e831d`：`docs/ci/r423-index.py` 与 runner `.github/workflows/r423-index.yml` 同笔，"
    "`paths` 指 runner 自身路径）：`index-tail.md` 225,382 → 227,061（+1,679，306 → 308 行，"
    "接第 418、419 两行各 890 与 787 字节，表行二百六十八 → 二百七十条、数据 153–419）；"
    "`rounds/README.md` 205,093 → 206,215（+1,122，527 → 529 行，两行各 609 与 511 字节，"
    "份数句等长换成「到 Round 418，共三百八十四份」，不占字节）。"
)
P2 = (
    "站点三页 `74d96b4`（载荷 `a2bd53f`，runner `.github/workflows/r423-site.yml` 与载荷同笔）："
    "`map.html` 181,061 → 182,471（第 417、418 两行 656 与 684 字节，`</table>` 随两行下移到第 596 行，"
    "表后句句首推到「第 418 行」、链尾前再补一句 68 字节）；`now.html` 21,897 → 21,772"
    "（四张卡进 422 与 421 两张 454 与 495，退掉 418 与 417 两张 576 与 495，卡片净减 122、台账句短三字节，整页净减 125）；"
    "`index.html` 84,963 → 85,652（`Latest` 续 R421 与 R422 两段共 689 字节，"
    "末行两处 `round-420` 与一处「第 420 轮」等长换到 422，字节不动）。"
)
P3 = (
    "另记三处：这一笔补的是 R421、R422 两轮各自欠下的索引与站点各一笔——索引与站点同时落后两轮，所以章头一次跨两轮；"
    "两个表的行号口径差一行（索引行按「轮次 − 3」、`map.html` 表行按「轮次 − 4」），同一轮在两张表里落点不同，断言行首要用整串、别按下标反推；"
    "`map.html` 的两句话都写着「第 416 行」（句首与链尾），必须先把句子改净再插行，否则句子挪到第 597 行、按旧行号会改到新表行上；"
    "`now.html` 四卡切片只删 108 与 109 两张、留 106 与 107 在原位，收尾 `</ul>` 仍落在第 110 行。"
)
P4 = (
    "结构数照旧现量：`map.html` 的 `<tr><td>` 428 → 430（行首起始 304 → 306），「表已排到第」仍只一处、落点从第 595 行到第 597 行，"
    "`<table` 与 `</table>` 各 4；`now.html` 卡片仍四张，序为 422–419；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。"
    "另补两处尾段的分隔：`reading-map.md` 的 R419 与 R421 两条、`site-nav-audit.md` 的 R419 与 R421 两条原先都贴着，"
    "是上一笔接子弹时漏的空行，本轮各补一行，往后一笔一空行。"
)
def build_p5(total_tok, delta_tok):
    return (
        "十六页合计按现量相加：525,855 → 527,829（三页 287,921 → 289,606，增 1,974："
        "`map.html` 1,410、`now.html` −125、`index.html` 689；其余十三页一字未动）。"
        f"五份描述型台账随本笔一起到 {total_tok} 字节（核对单 {PC}、短链总账 {INV_BYTES:,}、"
        f"阅读地图 {RM_BYTES:,}、导航审计 {NA_BYTES:,}、对账页 {SU_BYTES:,}），比上一笔的 480,825 长出 {delta_tok} 字节；"
        "这一笔仍是先落短链、再排其余，两轮之间的账才对得上。"
    )


# two passes: the pc chapter carries the five-ledger total, which itself counts pc
delta_w = 5
for _ in range(4):
    P2L = P[:924] + [HEAD, "", P1, "", P2, "", P3, "", P4, "", build_p5(TOTAL, "Z" * delta_w), ""] + P[924:]
    PC_BYTES = len(dump("docs/publish-checks.md", P2L))
    TOT = PC_BYTES + INV_BYTES + RM_BYTES + NA_BYTES + SU_BYTES
    delta = TOT - 480825
    assert len(f"{TOT:,}") == 7, f"{TOT:,}"
    if len(f"{delta:,}") == delta_w:
        break
    delta_w = len(f"{delta:,}")
else:
    sys.exit("publish-checks total never settled")

TEXT_P = ("\n".join(P2L).replace(TOTAL, f"{TOT:,}").replace("Z" * delta_w, f"{delta:,}", 1)
          .replace(PC, f"{PC_BYTES:,}"))
assert TOTAL not in TEXT_P and PC not in TEXT_P and "Z" * delta_w not in TEXT_P
P3L = TEXT_P.split("\n")
PC_OUT = dump("docs/publish-checks.md", P3L)
assert len(PC_OUT) == PC_BYTES, (len(PC_OUT), PC_BYTES)

TEXT_R = "\n".join(R2).replace(PC, f"{PC_BYTES:,}")
assert len(TEXT_R.encode()) == RM_BYTES
R3L = TEXT_R.split("\n")

report = [
    ("docs/publish-checks.md", PC_OUT, len(P3L), EXPECT_PC),
    ("docs/shortlink-inventory.md", INV_OUT, len(I2), EXPECT_INV),
    ("docs/reading-map.md", TEXT_R.encode(), len(R3L), EXPECT_RM),
    ("docs/site-nav-audit.md", NA_OUT, len(N2), EXPECT_NA),
    ("docs/rounds/sums-audit.md", SU_OUT, len(S2), EXPECT_SU),
]
total = 0
for rel, blob, elems, before in report:
    total += len(blob)
    print(f"{rel:34s} {before:>7d} -> {len(blob):>7d} ({len(blob)-before:+5d})  elems {elems}  sha1 {sha(blob)[:10]}")
print(f"{'five ledgers':34s} {480825:>7d} -> {total:>7d} ({total-480825:+5d})")

if os.environ.get("DRY") == "1":
    print("DRY run, nothing written")
    sys.exit(0)

(ROOT / "docs/publish-checks.md").write_text("\n".join(P3L), encoding="utf-8")
(ROOT / "docs/shortlink-inventory.md").write_text("\n".join(I2), encoding="utf-8")
(ROOT / "docs/reading-map.md").write_text("\n".join(R3L), encoding="utf-8")
(ROOT / "docs/site-nav-audit.md").write_text("\n".join(N2), encoding="utf-8")
(ROOT / "docs/rounds/sums-audit.md").write_text("\n".join(S2), encoding="utf-8")
print("written")
