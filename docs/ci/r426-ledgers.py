#!/usr/bin/env python3
# Round 426 ledger pass: five descriptive ledgers to the round 425 cross-section.
import sys
import hashlib
from pathlib import Path

EXPECT = {"docs/publish-checks.md": 170364, "docs/shortlink-inventory.md": 87989,
          "docs/reading-map.md": 129841, "docs/site-nav-audit.md": 89417,
          "docs/rounds/sums-audit.md": 8424}
BEFORE_TOTAL = 486035

ROOT = Path(__file__).resolve().parent
for _ in range(6):
    if (ROOT / "docs" / "publish-checks.md").exists():
        break
    ROOT = ROOT.parent
else:
    sys.exit("docs/ not found")

INV = "- Round 425 索引与站点两笔先后落地后合到 529,961（索引 `d73093d`、站点 `ad8de22`）：`map.html` 接上第 419、420 两行（671 与 644 字节）到 183,856，表后句句首推到「第 420 行」、又在链尾前补一句 68 字节；`now.html` 四张卡进 424 与 423 两张（455 与 510），退掉 420 与 419 两张（454 与 495，合计 949），卡片净增 16、台账句长三字节，整页净增 19 到 21,791；`index.html` 的 `Latest` 段续 R423 与 R424 两段共 728 字节到 86,380；处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。"
RM = "Round 425 索引与站点各一笔（索引 `d73093d`、站点 `ad8de22`）：补记页 227,061 → 228,722、主索引 206,215 → 207,368，表体止于第 421 行、表行二百七十二条，份数句到三百八十六份；站点三页到 183,856 / 21,791 / 86,380，`map.html` 表后句推到「第 420 行」并补一句 68 字节，`now.html` 四卡换 424–421；十六页 529,961（三页 292,027）。这一笔同时将五份描述型台账推到 R425 截面，其中核对单到 {PCB}、短链总账到 {INVB}，另三份随本页同笔换值；并在此订正上一条里的「三页 289,606」——三页真值是 289,895（182,471 + 21,772 + 85,652），那个数是从更早一轮的总结里误传下来的，此后三页一律按现量相加，不沿账面。"
NA = "Round 425 索引与站点两笔（索引 `d73093d`、站点 `ad8de22`）：`map.html` 接上第 419、420 两行（671 与 644 字节）到 183,856，`</table>` 随两行下移到第 599 行，表后句句首推到「第 420 行」，又在链尾前补一句 68 字节；`now.html` 四张卡进 424 与 423 两张（455 与 510），退掉 420 与 419 两张（454 与 495，合计 949），卡片净增 16、台账句长三字节，整页净增 19 到 21,791；`index.html` 的 `Latest` 段续 R423 与 R424 两段共 728 字节到 86,380。这一笔仍是「先改句子、再插行」：先改第 598 行的句首与链尾，再从未个 `</table>` 之前插两行（改前那个 `</table>` 在 1-based 597，插完两行落到 599、表后句落到 600），末了回查新数字与 `count(表已排到第) == 1`；`index.html` 那行里 `round-422` 两枚另加「第 422 轮」一枚，三处一并换到 424、以 `== 2` 断言住，字节才不跟着动。"
P1 = "索引两页 `d73093d`（载荷 `864189d`：`docs/ci/r425-index.py` 与 runner `.github/workflows/r425-index.yml` 同笔，`paths` 指 runner 自身路径）：`index-tail.md` 227,061 → 228,722（+1,661，308 → 310 行，接第 420、421 两行各 890 与 769 字节，表行二百七十 → 二百七十二条、数据 153–421）；`rounds/README.md` 206,215 → 207,368（+1,153，529 → 531 行，两行各 624 与 527 字节，份数句等长换成「到 Round 420，共三百八十六份」，不占字节）。"
P2 = "站点三页 `ad8de22`（载荷 `58f6366`，runner `.github/workflows/r425-site.yml` 与载荷同笔）：`map.html` 182,471 → 183,856（第 419、420 两行 671 与 644 字节，`</table>` 随两行下移到第 599 行，表后句句首推到「第 420 行」、链尾前再补一句 68 字节）；`now.html` 21,772 → 21,791（四张卡进 424 与 423 两张 455 与 510，退掉 420 与 419 两张 454 与 495，卡片净增 16、台账句长三字节，整页净增 19）；`index.html` 85,652 → 86,380（`Latest` 续 R423 与 R424 两段共 728 字节，末行两处 `round-422` 与一处「第 422 轮」等长换到 424，字节不动）。"
P3 = "另记三处：这一笔补的是 R423、R424 两轮各自欠下的索引与站点各一笔——索引与站点同时落后两轮，所以章头一次跨两轮；两个表的行号口径差一行（索引行按「轮次 − 3」、`map.html` 表行按「轮次 − 4」），同一轮在两张表里落点不同，断言行首要用整串、别按下标反推；`map.html` 的两句话都写着「第 418 行」（句首与链尾），必须先把句子改净再插行，否则句子挪到第 600 行、按旧行号会改到新表行上；`now.html` 四卡切片只删 108 与 109 两张、留 106 与 107 在原位，收尾 `</ul>` 仍落在第 110 行。"
P4 = "结构数照旧现量：`map.html` 的 `<tr><td>` 430 → 432（行首起始 306 → 308），「表已排到第」仍只一处、落点从第 598 行到第 600 行，`<table` 与 `</table>` 各 4，末个 `</table>` 从第 597 行到第 599 行；`now.html` 卡片仍四张，序为 424–421；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。另有两条口径在本笔写准：`now.html` 的「条」是数据行数（四百一十九版写 269，阅读地图那张表含表头两行与一行订正、写二百七十二条），`now.html` 四张卡的 318 与 381 是字数而字节是 454 与 495，改值按字节算。"
P5 = "十六页合计按现量相加：527,829 → 529,961（三页 289,895 → 292,027，增 2,132：`map.html` 1,385、`now.html` 19、`index.html` 728；其余十三页一字未动）。五份描述型台账随本笔一起到 {TOTAL} 字节（核对单 {PCB}、短链总账 {INVB}、阅读地图 {RMB}、导航审计 {NAB}、对账页 {SUB}），比上一笔的 486,035 长出 {DELTA} 字节；这一笔仍是先落短链、再排其余，两轮之间的账才对得上。"

def load(rel):
    return (ROOT / rel).read_text(encoding="utf-8").split("\n")


def dump(rel, lines):
    return "\n".join(lines).encode("utf-8")


def sha(b):
    return hashlib.sha1(b).hexdigest()


def check(rel, lines):
    b = dump(rel, lines)
    print(f"{rel:34s} -> {len(b):>7d} ({len(b)-EXPECT[rel]:+5d})  elems {len(lines):>4d}  sha1 {sha(b)[:10]}")
    return b, len(b)


# ---------- shortlink-inventory.md ----------
I = load("docs/shortlink-inventory.md")
assert len("\n".join(I).encode()) == EXPECT["docs/shortlink-inventory.md"]
assert I[2].startswith("时点：Round 423（2027-01-02）。") and "页面合计 527,829 字节" in I[2]
assert I[10].startswith("| `map.html` | 182,471 | 24 | 22 |") and I[13].startswith("| `now.html` | 21,772 | 26 | 24 |") and I[15].startswith("| `index.html` | 85,652 | 19 | 18 |")
assert I[302].startswith("- Round 423 索引与站点两笔先后落地后合到 527,829")
assert I[303] == "" and I[304] == ""
I[2] = I[2].replace("时点：Round 423", "时点：Round 425", 1).replace("页面合计 527,829 字节", "页面合计 529,961 字节", 1)
assert "时点：Round 425" in I[2] and "页面合计 529,961 字节" in I[2]
I[10] = I[10].replace("182,471", "183,856", 1)
I[13] = I[13].replace("21,772", "21,791", 1)
I[15] = I[15].replace("85,652", "86,380", 1)
assert "183,856" in I[10] and "21,791" in I[13] and "86,380" in I[15]
I2 = I[:304] + [INV, ""] + I[304:]
INV_OUT, INV_BYTES = check("docs/shortlink-inventory.md", I2)

# ---------- reading-map.md ----------
PCB0 = "999,999"
R = load("docs/reading-map.md")
assert len("\n".join(R).encode()) == EXPECT["docs/reading-map.md"]
assert "（Round 423）" in R[4]
assert R[12].startswith("| 首页 | `index.html` | 85,652 | `74d96b4` |") and R[19].startswith("| Map | `map.html` | 182,471 | `74d96b4` |") and R[20].startswith("| Now | `now.html` | 21,772 | `74d96b4` |")
assert R[50].startswith("| 主索引 | 同仓 `docs/rounds/README.md` | 206,215 字节 | 一轮一行，表体止于第 418 行 |")
assert R[51].startswith("| 补记 | 同仓 `docs/rounds/index-tail.md` | 227,061 字节，表行二百七十条（含表头两行，数据 153–419")
assert R[52].startswith("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 418 行 |")
assert "`docs/publish-checks.md`（170,364 字节）" in R[54] and "`docs/shortlink-inventory.md`（87,989 字节）" in R[54]
assert R[532].startswith("Round 423 索引与站点各一笔") and R[533] == "" and R[534] == ""
R[4] = R[4].replace("（Round 423）", "（Round 425）", 1)
R[12] = R[12].replace("85,652", "86,380", 1).replace("`74d96b4`", "`ad8de22`", 1)
R[19] = R[19].replace("182,471", "183,856", 1).replace("`74d96b4`", "`ad8de22`", 1)
R[20] = R[20].replace("21,772", "21,791", 1).replace("`74d96b4`", "`ad8de22`", 1)
R[50] = R[50].replace("206,215 字节", "207,368 字节", 1).replace("第 418 行", "第 421 行", 1)
R[51] = R[51].replace("227,061 字节", "228,722 字节", 1).replace("表行二百七十条", "表行二百七十二条", 1).replace("数据 153–419", "数据 153–421", 1)
R[52] = R[52].replace("第 418 行", "第 420 行", 1)
R[54] = R[54].replace("（170,364 字节）", f"（{PCB0} 字节）", 1).replace("（87,989 字节）", f"（{INV_BYTES:,} 字节）", 1)
assert "`ad8de22`" in R[12] and "第 421 行" in R[50] and "第 420 行" in R[52] and "二百七十二条" in R[51]
RM_PROSE = RM.format(PCB=PCB0, INVB=f"{INV_BYTES:,}")
R2 = R[:534] + [RM_PROSE, ""] + R[534:]
RM_OUT, RM_BYTES = check("docs/reading-map.md", R2)

# ---------- site-nav-audit.md ----------
N = load("docs/site-nav-audit.md")
assert len("\n".join(N).encode()) == EXPECT["docs/site-nav-audit.md"]
assert N[55].endswith("R423 复算 527,829（三页净涨 1,974：`map.html` 1,410、`now.html` −125、`index.html` 689）。")
assert N[278].startswith("Round 423 索引与站点两笔") and N[279] == "" and N[280] == ""
N[55] = N[55] + "R425 复算 529,961（三页净涨 2,132：`map.html` 1,385、`now.html` 19、`index.html` 728）。"
N2 = N[:280] + [NA, ""] + N[280:]
NA_OUT, NA_BYTES = check("docs/site-nav-audit.md", N2)

# ---------- sums-audit.md ----------
S = load("docs/rounds/sums-audit.md")
assert len("\n".join(S).encode()) == EXPECT["docs/rounds/sums-audit.md"]
assert S[90].startswith("| R423 | `74d96b4` | 85,652 | 182,471 | 21,772 | 527,829 | 527,829 | 0 |") and S[91] == ""
SU_ROW = "| R425 | `ad8de22` | 86,380 | 183,856 | 21,791 | 529,961 | 529,961 | 0 |"
S2 = S[:91] + [SU_ROW] + S[91:]
SU_OUT, SU_BYTES = check("docs/rounds/sums-audit.md", S2)

# ---------- publish-checks.md ----------
P = load("docs/publish-checks.md")
assert len("\n".join(P).encode()) == EXPECT["docs/publish-checks.md"]
assert P[924] == "### Round 423"
assert P[934].startswith("十六页合计按现量相加：525,855 → 527,829") and P[935] == "" and P[936] == ""
BASE = P[:936]
TAIL = P[936:]
delta_w = 5
for _ in range(4):
    body = ["### Round 425", "", P1, "", P2, "", P3, "", P4, "",
            P5.format(TOTAL="000,000", PCB=PCB0, INVB=f"{INV_BYTES:,}", RMB=f"{RM_BYTES:,}", NAB=f"{NA_BYTES:,}", SUB=f"{SU_BYTES:,}", DELTA="Z" * delta_w), ""]
    P2L = BASE + body + TAIL
    PC_BYTES = len(dump("docs/publish-checks.md", P2L))
    TOT = PC_BYTES + INV_BYTES + RM_BYTES + NA_BYTES + SU_BYTES
    delta = TOT - BEFORE_TOTAL
    if len(f"{TOT:,}") == 7 and len(f"{delta:,}") == delta_w:
        break
    delta_w = len(f"{delta:,}")
else:
    sys.exit("total never settled")
assert len(f"{PC_BYTES:,}") == 7
TXT = "\n".join(P2L).replace("000,000", f"{TOT:,}", 1).replace(PCB0, f"{PC_BYTES:,}").replace("Z" * delta_w, f"{delta:,}", 1)
assert "000,000" not in TXT and PCB0 not in TXT and "Z" * delta_w not in TXT
P3L = TXT.split("\n")
PC_OUT, _ = check("docs/publish-checks.md", P3L)
assert len(PC_OUT) == PC_BYTES
TXT_R = "\n".join(R2).replace(PCB0, f"{PC_BYTES:,}")
assert len(TXT_R.encode()) == RM_BYTES, (len(TXT_R.encode()), RM_BYTES)
R3L = TXT_R.split("\n")

TOTAL_OUT = PC_BYTES + INV_BYTES + RM_BYTES + NA_BYTES + SU_BYTES
print(f"{'five ledgers':34s} {BEFORE_TOTAL:>7d} -> {TOTAL_OUT:>7d} ({TOTAL_OUT-BEFORE_TOTAL:+5d})")

if __import__("os").environ.get("DRY") == "1":
    print("DRY run, nothing written")
    sys.exit(0)

(ROOT / "docs/publish-checks.md").write_text("\n".join(P3L), encoding="utf-8")
(ROOT / "docs/shortlink-inventory.md").write_text("\n".join(I2), encoding="utf-8")
(ROOT / "docs/reading-map.md").write_text("\n".join(R3L), encoding="utf-8")
(ROOT / "docs/site-nav-audit.md").write_text("\n".join(N2), encoding="utf-8")
(ROOT / "docs/rounds/sums-audit.md").write_text("\n".join(S2), encoding="utf-8")
print("written")
