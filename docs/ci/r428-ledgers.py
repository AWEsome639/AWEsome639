#!/usr/bin/env python3
# Round 428 ledger pass: five descriptive ledgers to the round 427 cross-section.
import sys
import hashlib
from pathlib import Path

EXPECT = {"docs/publish-checks.md": 173354, "docs/shortlink-inventory.md": 88601,
          "docs/reading-map.md": 130627, "docs/site-nav-audit.md": 90483,
          "docs/rounds/sums-audit.md": 8497}
BEFORE_TOTAL = 491562

ROOT = Path(__file__).resolve().parent
for _ in range(6):
    if (ROOT / "docs" / "publish-checks.md").exists():
        break
    ROOT = ROOT.parent
else:
    sys.exit("docs/ not found")

INV = "- Round 427 索引与站点两笔先后落地后合到 532,084（索引 `c9e515c`、站点 `7cb8e92`）：`map.html` 接上第 421、422 两行（671 与 644 字节）到 185,241，表后句句首推到「第 422 行」、又在链尾前补一句 68 字节；`now.html` 四张卡进 426 与 425 两张（455 与 510），退掉 422 与 421 两张（454 与 495，合计 949），卡片净增 16、台账句缩六字节，整页净增 10 到 21,801；`index.html` 的 `Latest` 段续 R425 与 R426 两段共 728 字节到 87,108；处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。"
RM = "Round 427 索引与站点各一笔（索引 `c9e515c`、站点 `7cb8e92`）：补记页 228,722 → 230,380、主索引 207,368 → 208,518，表体止于第 423 行、表行二百七十四条，份数句到三百八十八份；站点三页到 185,241 / 21,801 / 87,108，`map.html` 表后句推到「第 422 行」并补一句 68 字节，`now.html` 四卡换 426–423；十六页 532,084（三页 294,150）。这一笔同时将五份描述型台账推到 R427 截面，其中核对单到 {PCB}、短链总账到 {INVB}，另三份随本页同笔换值。"
NA = "Round 427 索引与站点两笔（索引 `c9e515c`、站点 `7cb8e92`）：`map.html` 接上第 421、422 两行（671 与 644 字节）到 185,241，`</table>` 随两行下移到第 601 行，表后句句首推到「第 422 行」，又在链尾前补一句 68 字节；`now.html` 四张卡进 426 与 425 两张（455 与 510），退掉 422 与 421 两张（454 与 495，合计 949），卡片净增 16、台账句缩六字节，整页净增 10 到 21,801；`index.html` 的 `Latest` 段续 R425 与 R426 两段共 728 字节到 87,108。这一笔仍是「先改句子、再插行」：先改第 602 行的句首与链尾，再从未个 `</table>` 之前插两行（改前那个 `</table>` 在 1-based 599，插完两行落到 601、表后句落到 602），末了回查新数字与 `count(表已排到第) == 1`；`index.html` 那行里 `round-424` 两枚另加「第 424 轮」一枚，三处一并换到 426、以 `== 2` 断言住，字节才不跟着动。"
P1 = "索引两页 `c9e515c`（载荷 `c3c3d43`：`docs/ci/r427-index.py` 与 runner `.github/workflows/r427-index.yml` 同笔，`paths` 指 runner 自身路径）：`index-tail.md` 228,722 → 230,380（+1,658，310 → 312 行，接第 422、423 两行各 887 与 769 字节，表行二百七十二 → 二百七十四条、数据 153–423）；`rounds/README.md` 207,368 → 208,518（+1,150，531 → 533 行，两行各 621 与 527 字节，份数句等长换成「到 Round 422，共三百八十八份」，不占字节）。"
P2 = "站点三页 `7cb8e92`（载荷 `8aba8b8`，runner `.github/workflows/r427-site.yml` 与载荷同笔）：`map.html` 183,856 → 185,241（第 421、422 两行 671 与 644 字节，`</table>` 随两行下移到第 601 行，表后句句首推到「第 422 行」、链尾前再补一句 68 字节）；`now.html` 21,791 → 21,801（四张卡进 426 与 425 两张 455 与 510，退掉 422 与 421 两张 454 与 495，卡片净增 16、台账句缩六字节，整页净增 10）；`index.html` 86,380 → 87,108（`Latest` 续 R425 与 R426 两段共 728 字节，末行两处 `round-424` 与一处「第 424 轮」等长换到 426，字节不动）。"
P3 = "另记三处：这一笔补的是 R425、R426 两轮各自欠下的索引与站点各一笔——索引与站点同时落后两轮，所以章头一次跨两轮；两个表的行号口径差一行（索引行按「轮次 − 3」、`map.html` 表行按「轮次 − 4」），同一轮在两张表里落点不同，断言行首要用整串、别按下标反推；`map.html` 的两句话都写着「第 420 行」（句首与链尾），必须先将句子改净再插行，否则句子挪到第 602 行、按旧行号会改到新表行上；`now.html` 四卡切片只删 108 与 109 两张、留 106 与 107 在原位，收尾 `</ul>` 仍落在第 110 行。"
P4 = "结构数照旧现量：`map.html` 的 `<tr><td>` 432 → 434（行首起始 308 → 310），「表已排到第」仍只一处、落点从第 600 行到第 602 行，`<table` 与 `</table>` 各 4，末个 `</table>` 从第 599 行到第 601 行；`now.html` 卡片仍四张，序为 426–423；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。另有两处口径在本笔写准：`now.html` 这一笔净增 10 是两笔相抵——换卡 +16、台账句缩 6（「二十二万八千七百二十二字节」缩成「二十三万零三百八十字节」），只看增量会误以为只换了几句话；`map.html` 这一笔净增 1,385 与 R425 那一笔完全相同（行宽 671 与 644、链句 68 都撞上），增量相同不代表没跑，判落地只认 `git log` 的数据提交、`ls-tree` 的字节与内容 sha1 三样。"
P5 = "十六页合计按现量相加：529,961 → 532,084（三页 292,027 → 294,150，增 2,123：`map.html` 1,385、`now.html` 10、`index.html` 728；其余十三页一字未动）。五份描述型台账随本笔一起到 {TOTAL} 字节（核对单 {PCB}、短链总账 {INVB}、阅读地图 {RMB}、导航审计 {NAB}、对账页 {SUB}），比上一笔的 491,562 长出 {DELTA} 字节；这一笔仍是先落短链、再排其余，两轮之间的账才对得上。"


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
assert I[2].startswith("时点：Round 425（2027-01-02）。") and "页面合计 529,961 字节" in I[2]
assert I[10].startswith("| `map.html` | 183,856 | 24 | 22 |") and I[13].startswith("| `now.html` | 21,791 | 26 | 24 |") and I[15].startswith("| `index.html` | 86,380 | 19 | 18 |")
assert I[304].startswith("- Round 425 索引与站点两笔先后落地后合到 529,961")
assert I[305] == "" and I[306] == ""
I[2] = I[2].replace("时点：Round 425", "时点：Round 427", 1).replace("页面合计 529,961 字节", "页面合计 532,084 字节", 1)
assert "时点：Round 427" in I[2] and "页面合计 532,084 字节" in I[2]
I[10] = I[10].replace("183,856", "185,241", 1)
I[13] = I[13].replace("21,791", "21,801", 1)
I[15] = I[15].replace("86,380", "87,108", 1)
assert "185,241" in I[10] and "21,801" in I[13] and "87,108" in I[15]
I2 = I[:306] + [INV, ""] + I[306:]
INV_OUT, INV_BYTES = check("docs/shortlink-inventory.md", I2)

# ---------- reading-map.md ----------
PCB0 = "999,999"
R = load("docs/reading-map.md")
assert len("\n".join(R).encode()) == EXPECT["docs/reading-map.md"]
assert "（Round 425）" in R[4]
assert R[12].startswith("| 首页 | `index.html` | 86,380 | `ad8de22` |") and R[19].startswith("| Map | `map.html` | 183,856 | `ad8de22` |") and R[20].startswith("| Now | `now.html` | 21,791 | `ad8de22` |")
assert R[50].startswith("| 主索引 | 同仓 `docs/rounds/README.md` | 207,368 字节 | 一轮一行，表体止于第 421 行 |")
assert R[51].startswith("| 补记 | 同仓 `docs/rounds/index-tail.md` | 228,722 字节，表行二百七十二条（含表头两行，数据 153–421")
assert R[52].startswith("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 420 行 |")
assert "`docs/publish-checks.md`（173,354 字节）" in R[54] and "`docs/shortlink-inventory.md`（88,601 字节）" in R[54]
assert R[534].startswith("Round 425 索引与站点各一笔") and R[535] == "" and R[536] == ""
R[4] = R[4].replace("（Round 425）", "（Round 427）", 1)
R[12] = R[12].replace("86,380", "87,108", 1).replace("`ad8de22`", "`7cb8e92`", 1)
R[19] = R[19].replace("183,856", "185,241", 1).replace("`ad8de22`", "`7cb8e92`", 1)
R[20] = R[20].replace("21,791", "21,801", 1).replace("`ad8de22`", "`7cb8e92`", 1)
R[50] = R[50].replace("207,368 字节", "208,518 字节", 1).replace("第 421 行", "第 423 行", 1)
R[51] = R[51].replace("228,722 字节", "230,380 字节", 1).replace("表行二百七十二条", "表行二百七十四条", 1).replace("数据 153–421", "数据 153–423", 1)
R[52] = R[52].replace("第 420 行", "第 422 行", 1)
R[54] = R[54].replace("（173,354 字节）", f"（{PCB0} 字节）", 1).replace("（88,601 字节）", f"（{INV_BYTES:,} 字节）", 1)
assert "`7cb8e92`" in R[12] and "第 423 行" in R[50] and "第 422 行" in R[52] and "二百七十四条" in R[51]
RM_PROSE = RM.format(PCB=PCB0, INVB=f"{INV_BYTES:,}")
R2 = R[:536] + [RM_PROSE, ""] + R[536:]
RM_OUT, RM_BYTES = check("docs/reading-map.md", R2)

# ---------- site-nav-audit.md ----------
N = load("docs/site-nav-audit.md")
assert len("\n".join(N).encode()) == EXPECT["docs/site-nav-audit.md"]
assert N[55].endswith("R425 复算 529,961（三页净涨 2,132：`map.html` 1,385、`now.html` 19、`index.html` 728）。")
assert N[280].startswith("Round 425 索引与站点两笔") and N[281] == "" and N[282] == ""
N[55] = N[55] + "R427 复算 532,084（三页净涨 2,123：`map.html` 1,385、`now.html` 10、`index.html` 728）。"
N2 = N[:282] + [NA, ""] + N[282:]
NA_OUT, NA_BYTES = check("docs/site-nav-audit.md", N2)

# ---------- sums-audit.md ----------
S = load("docs/rounds/sums-audit.md")
assert len("\n".join(S).encode()) == EXPECT["docs/rounds/sums-audit.md"]
assert S[91].startswith("| R425 | `ad8de22` | 86,380 | 183,856 | 21,791 | 529,961 | 529,961 | 0 |") and S[92] == ""
SU_ROW = "| R427 | `7cb8e92` | 87,108 | 185,241 | 21,801 | 532,084 | 532,084 | 0 |"
S2 = S[:92] + [SU_ROW] + S[92:]
SU_OUT, SU_BYTES = check("docs/rounds/sums-audit.md", S2)

# ---------- publish-checks.md ----------
P = load("docs/publish-checks.md")
assert len("\n".join(P).encode()) == EXPECT["docs/publish-checks.md"]
assert P[936] == "### Round 425"
assert P[946].startswith("十六页合计按现量相加：527,829 → 529,961")
assert P[947] == "" and P[948] == ""
BASE = P[:948]
TAIL = P[948:]
delta_w = 5
for _ in range(4):
    body = ["### Round 427", "", P1, "", P2, "", P3, "", P4, "",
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
