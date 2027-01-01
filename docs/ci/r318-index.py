import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
IT = ROOT / "docs/rounds/index-tail.md"
RB = ROOT / "docs/rounds/README.md"

SB = "\u3000"

ROW_TAIL = ("| 317 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 "
            "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、"
            "`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、"
            "`docs/rounds/round-317.md` | 索引两页接上第 316 行（补记页表行一百六十七 → 一百六十八条、"
            "主索引份数句推到 Round 316 / 二百八十一份），「维护口径」这一轮未添；站点三页一笔："
            "map 补第 316 行、到 98,998、表后句改到 316 并注明这一行是 R317 补的，"
            "now 四卡换 313–316、台账句到 `round-316.md` / 一百六十七条 / 十一万四千零一字节 / 第 316 行、到 21,866，"
            "首页 `Latest` 补 R316 一段、到 38,100；四份描述型台账分两支收口到 396,898；末者建档，"
            "顺带补齐主索引里被截在第 `914424f` 处的第 316 行。这一轮两处坑都在「眼睛看出来的数」上："
            "缩进手写五个空格、实际四个，改 `lstrip()` 认字；首页末行的 `315` 看着两处、实际三处，"
            "先 `count` 现量再换。 | index-tail 112,605 → 114,001、主索引 123,238 → 124,009 · `f1f940f`；"
            "map 98,121 → 98,998、now 21,908 → 21,866、index 37,717 → 38,100 · `eed9376`；"
            "核对单 50,503 → 51,387、短链总账 40,258 → 41,002 · `36d00f7`；"
            "阅读地图 82,053 → 82,569、导航审计 33,672 → 34,499 · `9679996`；"
            "round-317 新建 3,009 · `8889d34` |")

T = IT.read_text()
L = T.split("\n")
assert len(L) == 205, len(L)
assert L[175].startswith("| 316 | 站点 "), L[175][:40]
assert L[176] == "", repr(L[176])
n_row = T.count("| 317 |")
new_t = L[:176] + [ROW_TAIL] + L[176:]
new_t = "\n".join(new_t)
assert new_t.count("| 317 |") == n_row + 1, new_t.count("| 317 |")
assert new_t.count("\n") == len(new_t.split("\n")) - 1
assert new_t.endswith("\n"), "tail newline lost"
assert len(new_t.encode()) > len(T.encode())

RB_T = RB.read_text()
R = RB_T.split("\n")
assert len(R) == 426, len(R)
OLD_COUNT = "Round 36 到 Round 316，共二百八十一份"
NEW_COUNT = "Round 36 到 Round 317，共二百八十二份"
assert R[18].count(OLD_COUNT) == 1, R[18].count(OLD_COUNT)
assert R[18].count("395,680") == 1, R[18].count("395,680")
r18 = R[18].replace(OLD_COUNT, NEW_COUNT)
assert r18.count("Round 317") == R[18].count("Round 317") + 1, r18.count("Round 317")

SEG = (" Round 317 五笔数据一次全中，坑却都出在「眼睛看出来的数」上：站点那支头一版将缩进手写成五个空格"
       "（`startswith('     <b>Latest:</b> ')`），实际是四个，改 `lstrip()` 认字才过；"
       "首页末行里的 `315` 看着两处、实际三处（正文「第 315 轮」、href 的 `round-315.md`、锚文字 `round-315`），"
       "改成先 `n315 = IL[rr].count(...)` 现量、再拿 `n316 + n315` 断言才稳。"
       "台账 B 干跑打印 `site-nav-audit 33716 -> 34499`，看着像本机稿比远端多 44 字节，"
       "其实那 44 字节是载荷前面两次替换自己加进去的，判真值只认 `git cat-file -s`。"
       "`now.html` 连着两轮往短里走 —— 新卡 473 换掉 512，台账句那几处替换相抵净短 3。"
       "索引两页到 114,001 / 124,009，站点三页到 98,998 / 21,866 / 38,100，十六页合计 396,898。")
r18 = r18 + SEG

ROW316 = ("| 316 | 2027-01-01 | [round-316.md](round-316.md) | 索引两页接上第 315 行：补记页 111,127 → 112,605、"
          "主索引 122,150 → 123,238、份数句到二百八十份（`914424f`）；站点三页一笔，map 接上第 315 行、到 98,121，"
          "now 四卡换 312–315、到 21,908，首页补 R315 一段、到 37,717（`f95956a`），十六页合计 395,680；"
          "四份描述型台账分两支收口（`9ad292f` / `964bec4`），建档 2,965（`230bc43`）；"
          "索引两页表行到一百六十七条。这一轮六处栽在同一件事：凡断言整页或整档出现几次，都先猜数。|")
ROW317 = ("| 317 | 2027-01-01 | [round-317.md](round-317.md) | 索引两页接上第 316 行：补记页 112,605 → 114,001、"
          "主索引 123,238 → 124,009、份数句到二百八十一份（`f1f940f`）；站点三页一笔，map 接上第 316 行、到 98,998，"
          "now 四卡换 313–316、到 21,866，首页补 R316 一段、到 38,100（`eed9376`），十六页合计 396,898；"
          "四份描述型台账分两支收口（`36d00f7` / `9679996`），建档 3,009（`8889d34`）；"
          "索引两页表行到一百六十八条。这一轮补齐了上一轮截在第 `914424f` 处的那行；坑在缩进与行内处数，别用眼睛数。|")

assert R[302].startswith("| 316 | 2027-01-01"), R[302][:40]
assert R[302].endswith("（`914424f`）；"), repr(R[302][-30:])
assert R[303] == "", repr(R[303])
n317 = RB_T.count("| 317 | 2027-01-01")
new_r = R[:302] + [ROW316, ROW317] + R[303:]
new_r[18] = r18
new_rb = "\n".join(new_r)
assert new_rb.count("| 317 | 2027-01-01") == n317 + 1
assert new_rb.count("| 316 | 2027-01-01") == RB_T.count("| 316 | 2027-01-01"), new_rb.count("| 316 | 2027-01-01")
assert new_rb.endswith("\n")

if os.environ.get("DRY"):
    print("index-tail", len(T.encode()), "->", len(new_t.encode()))
    print("rounds/README", len(RB_T.encode()), "->", len(new_rb.encode()))
    sys.exit(0)

IT.write_text(new_t)
RB.write_text(new_rb)
print("index-tail", len(new_t.encode()))
print("rounds/README", len(new_rb.encode()))
