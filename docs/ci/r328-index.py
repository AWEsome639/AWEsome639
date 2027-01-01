import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = """| 327 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-327.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 326 行（补记页表行一百七十七 → 一百七十八条、主索引份数句推到 Round 327 / 二百九十二份）；站点三页一笔：map 补第 326 行、到 110,240，两段表后句一起推到 326 与 325，now 四卡换 326–323、台账句到 `round-326.md` / 一百七十七条 / 十二万八千三百三十一字节 / 第 326 行、到 21,856，首页 `Latest` 补 R326 一段、到 44,137；四份描述型台账按现量口径收口到 414,167；末者建档，另在对账页表末补 R327 一行。这一轮的坑长在缩进上：map 两段表后句与 now 的 `<ul class="now">` 行首各有四个空格，按行首对齐去断言零命中，改 `lstrip()` 才认出来；now 页三处同名 ul，装卡片的是中间那处，得看下一行有没有 `class="round" href`。 | index-tail 126,814 → 128,331、主索引 135,580 → 136,983 · `1215a28`；map 109,173 → 110,240、now 21,803 → 21,856、index 43,620 → 44,137 · `ad5cc82`；核对单 61,132 → 62,437、短链总账 48,503 → 49,077 · `53b76fa`；阅读地图 89,145 → 89,826、导航审计 41,983 → 42,611 · `557467a`；round-327 新建 4,091 → 3,968 · `1b202ee` `2e73378`；sums-audit 3,405 → 3,533 · `efbf407` |"""

TAIL_P = """ Round 327 七笔数据、两仓：索引两页接上第 326 行、到 128,331 与 136,983（`1215a28`），份数句到二百九十二份；站点三页一笔到 110,240 / 21,856 / 44,137（`ad5cc82`），map 补第 326 行、两段表后句一起推到 326 与 325，now 四卡换 326–323；四份描述型台账按现量口径分两支收口到 414,167（`53b76fa` / `557467a`），建档 3,968（`1b202ee`），另在对账页表末补 R327 一行（`efbf407`）。另记：合计改作「只认现量相加」之后第一次跑，上一轮真值 412,530 加本轮三页增量 1,637 得 414,167，干跑打印、落地量、台账数三处全等；`map.html` 的两段表后句与 `now.html` 的 `<ul class="now">` 行首都带四个空格，按行首对齐断言会零命中，得先 `lstrip()`；now 页三处同名 ul 里装卡片的是中间那处，按序号取会取到页尾那个空的，改看下一行有没有 `class="round" href`。"""

ROW327_TABLE = """| 327 | 2027-01-01 | [round-327.md](round-327.md) | 索引两页接上第 326 行：补记页 126,814 → 128,331、主索引 135,580 → 136,983、份数句到二百九十二份 | 站点三页一笔：map 109,173 → 110,240、now 21,803 → 21,856、index 43,620 → 44,137；四份台账 62,437 / 49,077 / 89,826 / 42,611；十六页合计 414,167（现量口径） | `1215a28` `ad5cc82` `53b76fa` `557467a` `1b202ee` `efbf407` |"""

p = ROOT / "docs/rounds/index-tail.md"
s = p.read_text(encoding="utf-8")
L = s.split("\n")
hits = [i for i, l in enumerate(L) if l.startswith("| 326 | 站点 ")]
assert len(hits) == 1, ("anchor 326", hits)
i = hits[0]
assert L[i + 1] == "", ("next not blank", repr(L[i + 1][:40]))
assert "| 327 |" not in s
L.insert(i + 1, ROW)
assert L[i + 1].startswith("| 327 | 站点 ") and L[i + 2] == ""
out_tail = "\n".join(L)
assert out_tail.count("| 327 | 站点 ") == 1

q = ROOT / "docs/rounds/README.md"
t = q.read_text(encoding="utf-8")
old_count = "Round 36 到 Round 326，共二百九十一份"
assert t.count(old_count) == 1, ("count sentence", t.count(old_count))
t = t.replace(old_count, "Round 36 到 Round 327，共二百九十二份")
M = t.split("\n")
assert M[18].endswith("改完 list 一律从 list 重建。"), repr(M[18][-40:])
M[18] = M[18] + TAIL_P
assert M[18].count("sums-audit.md") == 1
hit = [j for j, l in enumerate(M) if l.startswith("| 326 | 2027-01-01 |")]
assert len(hit) == 1, ("table row 326", hit)
j = hit[0]
assert M[j + 1] == "", ("after 326 row not blank", repr(M[j + 1][:30]))
M.insert(j + 1, ROW327_TABLE)
assert M[j + 1].startswith("| 327 | 2027-01-01 |") and M[j + 2] == ""
out_main = "\n".join(M)
assert out_main.count("| 327 | 2027-01-01 |") == 1
assert out_main.count("| 327 | 站点 ") == 0

if os.environ.get("DRY"):
    print("index-tail", len(out_tail.encode()))
    print("README", len(out_main.encode()))
    sys.exit(0)

p.write_text(out_tail, encoding="utf-8")
q.write_text(out_main, encoding="utf-8")
print("index-tail", len(out_tail.encode()))
print("README", len(out_main.encode()))
