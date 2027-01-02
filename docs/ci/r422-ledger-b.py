#!/usr/bin/env python3
# Round 422 ledger B: reading-map.md + site-nav-audit.md + sums-audit.md to the R421 cross-section.
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _ in range(6):
    if (ROOT / "docs").is_dir():
        break
    ROOT = ROOT.parent

RM = ROOT / "docs/reading-map.md"
NA = ROOT / "docs/site-nav-audit.md"
SU = ROOT / "docs/rounds/sums-audit.md"

EXPECT_RM = 129182
EXPECT_NA = 88443
EXPECT_SU = 8351
DRY = os.environ.get("DRY") == "1"

PC_BYTES = 167476
INV_BYTES = 87373

RM_TAIL = ("Round 421 索引与站点各一笔（索引 `617ac37`、站点 `add2df1`）：补记页 223,703 → 225,382、主索引 203,968 → 205,093，"
           "表体止于第 416 行、表行二百六十八条，份数句到三百八十二份；站点三页到 181,061 / 21,897 / 84,963，"
           "`map.html` 表后句推到「第 416 行」并补一句 68 字节，`now.html` 四卡换 420–417；十六页 525,855（三页 287,921）。"
           f"这一笔同时将五份描述型台账推到 R421 截面，其中核对单到 {PC_BYTES:,}、短链总账到 {INV_BYTES:,}，另三份随本页同笔换值。")

NA_ADD = ("R421 复算 525,855（三页净涨 2,017：`map.html` 1,410、`now.html` −82、`index.html` 689）。")

NA_TAIL = ("Round 421 索引与站点两笔（索引 `617ac37`、站点 `add2df1`）：`map.html` 接上第 415、416 两行（656 与 684 字节）到 181,061，"
           "`</table>` 随两行下移到第 594 行，表后句句首推到「第 416 行」，又在链尾前补一句 68 字节；"
           "`now.html` 四张卡进 420 与 419 两张（454 与 495），退掉 416 与 415 两张（539 与 495），卡片净减 85、台账句长三字节，整页净减 82 到 21,897；"
           "`index.html` 的 `Latest` 段续 R419 与 R420 两段共 689 字节到 84,963。这一轮仍是「先改句子、再插行」：先改第 593 行的句首与链尾，"
           "再从末尾 `</table>` 的下标处插两行，末了回查新数字与 `count(表已排到第) == 1`，一次就过。")

SU_ROW = "| R421 | `add2df1` | 84,963 | 181,061 | 21,897 | 525,855 | 525,855 | 0 |"


def build_rm():
    R = RM.read_text(encoding="utf-8").split("\n")
    assert len(R) == 531, len(R)
    assert R[4].startswith("表里的字节数是 2027-01-02 当轮（Round 419）的"), R[4][:40]
    assert R[12] == "| 首页 | `index.html` | 84,274 | `f511aec` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |", R[12]
    assert R[19] == "| Map | `map.html` | 179,651 | `f511aec` | 第一次来先看哪三页；这十六页按轮次怎么长出来的 |", R[19]
    assert R[20] == "| Now | `now.html` | 21,979 | `f511aec` | 四件在动的事、最近四轮改了什么、还欠着哪几条，早先那十三张图收在一处可展开区 |", R[20]
    assert R[50] == "| 主索引 | 同仓 `docs/rounds/README.md` | 203,968 字节 | 一轮一行，表体止于第 414 行 |", R[50]
    assert R[51].startswith("| 补记 | 同仓 `docs/rounds/index-tail.md` | 223,703 字节，表行二百六十六条（含表头两行，数据 153–415"), R[51][:60]
    assert R[52] == "| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 414 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |", R[52]
    assert "165,464 字节" in R[54] and "86,759 字节" in R[54], R[54][:60]
    assert R[528].startswith("Round 419 索引与站点各一笔"), R[528][:30]
    assert R[529] == "" and R[530] == "", [R[529], R[530]]
    assert "\n".join(R).count("525,855") == 0

    R[4] = R[4].replace("Round 419", "Round 421")
    R[12] = R[12].replace("84,274", "84,963").replace("`f511aec`", "`add2df1`")
    R[19] = R[19].replace("179,651", "181,061").replace("`f511aec`", "`add2df1`")
    R[20] = R[20].replace("21,979", "21,897").replace("`f511aec`", "`add2df1`")
    R[50] = "| 主索引 | 同仓 `docs/rounds/README.md` | 205,093 字节 | 一轮一行，表体止于第 416 行 |"
    R[51] = R[51].replace("223,703", "225,382").replace("二百六十六条", "二百六十八条").replace("153–415", "153–417")
    R[52] = "| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 416 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |"
    R[54] = R[54].replace("165,464 字节", f"{PC_BYTES:,} 字节").replace("86,759 字节", f"{INV_BYTES:,} 字节")
    new = R[:529] + [RM_TAIL, ""] + R[529:]
    return "\n".join(new)


def build_na():
    N = NA.read_text(encoding="utf-8").split("\n")
    assert len(N) == 277, len(N)
    assert N[55].endswith("R419 复算 523,838（三页净涨 2,423：`map.html` 1,561、`now.html` 43、`index.html` 819）。"), N[55][-60:]
    assert N[274].startswith("Round 419 索引与站点两笔"), N[274][:30]
    assert N[275] == "" and N[276] == "", [N[275], N[276]]
    assert "\n".join(N).count("525,855") == 0
    N[55] = N[55] + NA_ADD
    new = N[:275] + [NA_TAIL, ""] + N[275:]
    return "\n".join(new)


def build_su():
    S = SU.read_text(encoding="utf-8").split("\n")
    assert len(S) == 117, len(S)
    assert S[87].startswith("| R417 |"), S[87][:20]
    assert S[88].startswith("| R419 |"), S[88][:20]
    assert S[89] == "", S[89]
    assert "\n".join(S).count("| R421 |") == 0
    new = S[:89] + [SU_ROW] + S[89:]
    return "\n".join(new)


for name, t in (("reading-map", build_rm()), ("site-nav-audit", build_na()), ("sums-audit", build_su())):
    print(name, len(t.encode()), len(t.split("\n")))

if not DRY:
    rm_t, na_t, su_t = build_rm(), build_na(), build_su()
    assert len(rm_t.encode()) == EXPECT_RM, (len(rm_t.encode()), EXPECT_RM)
    assert len(na_t.encode()) == EXPECT_NA, (len(na_t.encode()), EXPECT_NA)
    assert len(su_t.encode()) == EXPECT_SU, (len(su_t.encode()), EXPECT_SU)
    RM.write_text(rm_t, encoding="utf-8")
    NA.write_text(na_t, encoding="utf-8")
    SU.write_text(su_t, encoding="utf-8")
    print("WROTE")
