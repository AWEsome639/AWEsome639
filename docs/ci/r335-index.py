import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def sub(s, pairs):
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return s


P = ROOT / "docs/rounds/index-tail.md"
s = P.read_text()
assert len(s.encode()) == 138218, len(s.encode())
L = s.split("\n")
k = [i for i, l in enumerate(L) if l.startswith("| 333 | 站点 ")]
assert len(k) == 1, k
assert L[k[0] + 1] == ""
n = sub(L[k[0]], [
    ("| 333 | 站点 ", "| 334 | 站点 "),
    ("round-333.md", "round-334.md"),
    ("索引两页接上第 332 行（补记页表行一百八十三 → 一百八十四条、主索引份数句推到 Round 333 / 二百九十八份）",
     "索引两页接上第 333 行（补记页表行一百八十四 → 一百八十五条、主索引份数句推到 Round 334 / 二百九十九份）"),
    ("map 补第 332 行、到 116,384，两段表后句一起推到 332 与 331",
     "map 补第 333 行、到 117,367，两段表后句一起推到 333 与 332"),
    ("now 四卡换 332–329、台账句到 `round-332.md` / 一百八十三条 / 十三万七千零五十字节 / 第 332 行、到 22,175",
     "now 四卡换 333–330、台账句到 `round-333.md` / 一百八十四条 / 十三万八千二百一十八字节 / 第 333 行、到 22,160"),
    ("首页 `Latest` 补 R332 一段、到 48,364", "首页 `Latest` 补 R333 一段、到 49,012"),
    ("四份描述型台账按现量口径收口到 424,857", "四份描述型台账按现量口径收口到 426,473"),
    ("另在对账页表末补 R333 一行", "另在对账页表末补 R334 一行"),
    ("这一轮的坑长在「照抄」与「常量」上：上一轮档案里写的尾句只当线索，`endswith` 得现读；同一个名字在页内出现几次也要现量，`round-331` 两处都在末行、改指之后归零；字节账按「新卡减被挤卡加台账句净长」三段拆，572 减 539 再减 6，净长 27。",
     "这一轮栽在三处断言常数上：`<tr><td>` 的行首数与子串数是两把尺（221 与 345），头一版拿同一个 `count` 写了两条；新接的段落自己又引了一遍那枚站点短号；合计出现几次也仍是猜的。改法是另推一支几百字节的小补丁，runner 里「补丁 → 主载荷」连跑。"),
])
L.insert(k[0] + 1, n)
out = "\n".join(L)
assert out.count("| 334 | 站点 ") == 1
assert out.count("424,857") == 1
assert out.count("426,473") == 1
print("tail", len(s.encode()), "->", len(out.encode()), "row", len(n.encode()))

SEG = (
    " Round 334 六笔数据、两仓：索引两页接上第 333 行、到 138,218 与 144,878（`adb339e`），份数句到二百九十九份；"
    "站点三页一笔到 117,367 / 22,160 / 49,012（`94ffe3d`），map 补第 333 行、两段表后句一起推到 333 与 332，now 四卡换 333–330；"
    "四份描述型台账按现量口径分两支收口到 426,473（`78f1f17` / `f7f3e83`），建档 3,986（`35a9439`），另在对账页表末补 R334 一行（`87ff9eb`）。"
    "另记：`<tr><td>` 的行首数与子串数是两把尺，一条断言里拿同一个 `count` 写两遍必自相矛盾；新接的段落自己又引了一遍那枚站点短号，断言要按「表 n 行加正文一枚」现量。"
)

P2 = ROOT / "docs/rounds/README.md"
t = P2.read_text()
assert len(t.encode()) == 144878, len(t.encode())
R = t.split("\n")
assert R[18].startswith("Round 36 到 Round 333，共二百九十八份")
assert "Round 334 六笔" not in R[18]
R[18] = R[18].replace("Round 36 到 Round 333，共二百九十八份", "Round 36 到 Round 334，共二百九十九份") + SEG
k2 = [i for i, l in enumerate(R) if l.startswith("| 333 | 2027-01-01 | [round-333.md]")]
assert len(k2) == 1, k2
r2 = sub(R[k2[0]], [
    ("| 333 | 2027-01-01 | [round-333.md](round-333.md) |", "| 334 | 2027-01-01 | [round-334.md](round-334.md) |"),
    ("索引两页接上第 332 行：补记页 135,882 → 137,050、主索引 142,543 → 143,676、份数句到二百九十八份",
     "索引两页接上第 333 行：补记页 137,050 → 138,218、主索引 143,676 → 144,878、份数句到二百九十九份"),
    ("站点三页一笔：map 115,401 → 116,384、now 22,148 → 22,175、index 47,660 → 48,364；四份台账 69,261 / 52,050 / 93,741 / 47,210；十六页合计 424,857（现量口径）",
     "站点三页一笔：map 116,384 → 117,367、now 22,175 → 22,160、index 48,364 → 49,012；四份台账 70,547 / 52,557 / 94,389 / 47,919；十六页合计 426,473（现量口径）"),
    ("`c35aa70` `cf29b36` `6fca24e` `17e846d` `25035e5` `bc37758`",
     "`adb339e` `94ffe3d` `78f1f17` `f7f3e83` `35a9439` `87ff9eb`"),
])
R.insert(k2[0] + 1, r2)
out2 = "\n".join(R)
assert out2.count("| 334 | 2027-01-01 |") == 1
print("README", len(t.encode()), "->", len(out2.encode()), "seg", len(SEG.encode()), "row", len(r2.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

P.write_text(out)
P2.write_text(out2)
