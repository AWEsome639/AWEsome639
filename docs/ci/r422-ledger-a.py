#!/usr/bin/env python3
# Round 422 ledger A: publish-checks.md + shortlink-inventory.md to the R421 cross-section.
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _ in range(6):
    if (ROOT / "docs").is_dir():
        break
    ROOT = ROOT.parent

PC = ROOT / "docs/publish-checks.md"
INV = ROOT / "docs/shortlink-inventory.md"

EXPECT_PC = 167476
EXPECT_INV = 87373
DRY = os.environ.get("DRY") == "1"

HEAD = "### Round 421"

P1 = ("索引两页 `617ac37`（载荷 `bd9de11`：`docs/ci/r421-index.py` 与 runner `.github/workflows/r421-index.yml` 同笔，"
      "`paths` 指 runner 自身路径）：`index-tail.md` 223,703 → 225,382（+1,679，304 → 306 行，接第 416、417 两行各 890 与 787 字节，"
      "表行二百六十六 → 二百六十八条、数据 153–417）；`rounds/README.md` 203,968 → 205,093（+1,125，525 → 527 行，两行各 609 与 511 字节，"
      "份数句从「到 Round 414」改到「到 Round 416，共三百八十二份」，多三字节）。")

P2 = ("站点三页 `add2df1`（载荷 `299e773`，runner `.github/workflows/r421-site.yml` 与载荷同笔）：`map.html` 179,651 → 181,061"
      "（第 415、416 两行 656 与 684 字节，`</table>` 随两行下移到第 594 行，表后句句首推到「第 416 行」、链尾前再补一句 68 字节）；"
      "`now.html` 21,979 → 21,897（四张卡进 420 与 419 两张 454 与 495，退掉 416 与 415 两张 539 与 495，卡片净减 85、台账句长三字节，整页净减 82）；"
      "`index.html` 84,274 → 84,963（`Latest` 段续 R419 与 R420 两段共 689 字节）。")

P3 = ("另记三处：这一笔补的是 R419、R420 两轮各自欠下的索引与站点各一笔——两仓同时落后两轮，所以章头一次跨两轮，索引数据先落库、站点再照新字节改台账句；"
      "`map.html` 两句都写着「第 414 行」（句首与链尾），必须先把句子改净再插行，若先插行，句子挪到第 595 行、按旧行号会改到新表行上；"
      "四卡切片的 `</ul>` 在插入后仍是第 110 行，下标按插入后数才不会错位。")

P4 = ("结构数照旧现量：`map.html` 的 `<tr><td>` 426 → 428（行首起始 302 → 304），「表已排到第」仍只一处、落点从第 593 行到第 595 行，"
      "`<table` 与 `</table>` 各 4。")

P5 = ("十六页合计按现量相加：523,838 → 525,855（三页 285,904 → 287,921，增 2,017：`map.html` 1,410、`now.html` −82、`index.html` 689；"
      "其余十三页一字未动）。")

BULLET = ("- Round 421 索引与站点两笔先后落地后合到 525,855（索引 `617ac37`、站点 `add2df1`）：`map.html` 接上第 415、416 两行（656 与 684 字节）到 181,061，"
          "表后句句首推到「第 416 行」、又在链尾前补一句 68 字节；`now.html` 四张卡进 420 与 419 两张（454 与 495），退掉 416 与 415 两张（539 与 495，合计 1,034），"
          "卡片净减 85、台账句长三字节，整页净减 82 到 21,897；`index.html` 的 `Latest` 段续 R419 与 R420 两段共 689 字节到 84,963；"
          "处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。")


def build_pc():
    P = PC.read_text(encoding="utf-8").split("\n")
    assert len(P) == 914, len(P)
    assert P[900] == "### Round 419", P[900]
    assert P[910].startswith("十六页合计按现量相加：521,415 → 523,838"), P[910][:30]
    assert P[911] == "" and P[912] == "" and P[913] == "", [P[911], P[912], P[913]]
    assert "\n".join(P).count("### Round 421") == 0
    assert "\n".join(P).count("525,855") == 0
    new = P[:911] + [""] + [HEAD, "", P1, "", P2, "", P3, "", P4, "", P5] + ["", "", ""]
    return "\n".join(new)


def build_inv():
    I = INV.read_text(encoding="utf-8").split("\n")
    assert len(I) == 301, len(I)
    assert I[2].startswith("时点：Round 419（2027-01-02）。"), I[2][:30]
    assert I[10] == "| `map.html` | 179,651 | 24 | 22 |", I[10]
    assert I[13] == "| `now.html` | 21,979 | 26 | 24 |", I[13]
    assert I[15] == "| `index.html` | 84,274 | 19 | 18 |", I[15]
    assert I[298].startswith("- Round 419 索引与站点两笔先后落地后合到 523,838"), I[298][:30]
    assert I[299] == "" and I[300] == "", [I[299], I[300]]
    assert "\n".join(I).count("525,855") == 0
    I[2] = I[2].replace("Round 419", "Round 421").replace("523,838", "525,855")
    I[10] = "| `map.html` | 181,061 | 24 | 22 |"
    I[13] = "| `now.html` | 21,897 | 26 | 24 |"
    I[15] = "| `index.html` | 84,963 | 19 | 18 |"
    new = I[:299] + ["", BULLET] + I[299:]
    return "\n".join(new)


pc_t = build_pc()
inv_t = build_inv()
for name, t in (("publish-checks", pc_t), ("shortlink-inventory", inv_t)):
    print(name, len(t.encode()), len(t.split("\n")))

if not DRY:
    assert len(pc_t.encode()) == EXPECT_PC, (len(pc_t.encode()), EXPECT_PC)
    assert len(inv_t.encode()) == EXPECT_INV, (len(inv_t.encode()), EXPECT_INV)
    PC.write_text(pc_t, encoding="utf-8")
    INV.write_text(inv_t, encoding="utf-8")
    print("WROTE")
