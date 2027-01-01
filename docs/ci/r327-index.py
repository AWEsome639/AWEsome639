import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = """| 326 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-326.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 325 行（补记页表行一百七十六 → 一百七十七条、主索引份数句推到 Round 326 / 二百九十一份）；站点三页一笔：map 补第 325 行、到 109,173，两段表后句一起推到 325 与 324，now 四卡换 325–322、台账句到 `round-325.md` / 一百七十六条 / 十二万六千八百一十四字节 / 第 325 行、到 21,803，首页 `Latest` 补 R325 一段、到 43,620；四份描述型台账分两支收口到 412,530；末者建档，另开 `docs/rounds/sums-audit.md` 把十六页合计的现量链钉住。这一轮的坑长在账上：合计从 Round 320 起五轮各高记六十六字节、Round 325 又把一千六百三十九少记成六百三十九，两条叠着连符号都翻，直到将 R313 之后的提交逐笔数过一遍才认出来。 | index-tail 125,457 → 126,814、主索引 134,607 → 135,580 · `809cdc8`；map 108,276 → 109,173、now 21,786 → 21,803、index 43,074 → 43,620 · `f206145`；核对单 60,058 → 61,132、短链总账 47,455 → 48,503 · `d9cc57a`；阅读地图 88,286 → 89,145、导航审计 41,015 → 41,983 · `035aa1f`；round-326 新建 2,870 · `0abd9e6`；sums-audit 新建 3,405 · `e7a630e` |"""

TAIL_P = """ Round 326 六笔数据、两仓：索引两页接上第 325 行、站点三页一笔将 map 推到 109,173、now 换成 322–325 四张、首页补 R325 一段，四份台账分两支收口，末者建档；十六页合计 412,530，首破四十一万。这一轮最要紧的不是加行，是查账：合计从 Round 320 起连错六轮，五轮各高记六十六字节、末一轮将 +1,639 误写 +639，两条叠着符号都翻；查法是将 R313 之后的提交逐笔 `git ls-tree -l` 数一遍，判某笔属哪轮别看说明里的 round 号（那是表行号，慢一拍），看 `now.html` 四张卡里最大的那张。这一轮由此新开一页 `docs/rounds/sums-audit.md`，记 R313 至 R326 的逐笔现量、差、复量的一行命令与判轮次的写法，此后合计只由现量相加，上一轮那个数只当参照。另有一坑在载荷出口：`N` 删改完却拼了原始串，四处替换全白做，改完 list 一律从 list 重建。"""

ROW326_TABLE = """| 326 | 2027-01-01 | [round-326.md](round-326.md) | 索引两页接上第 325 行：补记页 125,457 → 126,814、主索引 134,607 → 135,580、份数句到二百九十一份 | 站点三页一笔：map 108,276 → 109,173、now 21,786 → 21,803、index 43,074 → 43,620；四份台账 61,132 / 48,503 / 89,145 / 41,983；十六页合计 412,530（现量口径） | `809cdc8` `f206145` `d9cc57a` `035aa1f` `0abd9e6` `e7a630e` |"""

p = ROOT / "docs/rounds/index-tail.md"
s = p.read_text(encoding="utf-8")
L = s.split("\n")
hits = [i for i, l in enumerate(L) if l.startswith("| 325 | 站点 ")]
assert len(hits) == 1, ("anchor 325", hits)
i = hits[0]
assert L[i + 1] == "", ("next not blank", repr(L[i + 1][:40]))
assert "| 326 |" not in s
L.insert(i + 1, ROW)
assert L[i + 1].startswith("| 326 | 站点 ") and L[i + 2] == ""
out_tail = "\n".join(L)
assert out_tail.count("| 326 | 站点 ") == 1

q = ROOT / "docs/rounds/README.md"
t = q.read_text(encoding="utf-8")
old_count = "Round 36 到 Round 325，共二百九十份"
assert t.count(old_count) == 1, ("count sentence", t.count(old_count))
t = t.replace(old_count, "Round 36 到 Round 326，共二百九十一份")
M = t.split("\n")
assert M[18].endswith("下标位移便删不错行。"), repr(M[18][-40:])
M[18] = M[18] + TAIL_P
assert M[18].count("sums-audit.md") == 1
hit = [j for j, l in enumerate(M) if l.startswith("| 325 | 2027-01-01 |")]
assert len(hit) == 1, ("table row 325", hit)
j = hit[0]
assert M[j + 1] == "", ("after 325 row not blank", repr(M[j + 1][:30]))
M.insert(j + 1, ROW326_TABLE)
assert M[j + 1].startswith("| 326 | 2027-01-01 |") and M[j + 2] == ""
out_main = "\n".join(M)
assert out_main.count("| 326 | 2027-01-01 |") == 1
assert out_main.count("| 326 | 站点 ") == 0

if os.environ.get("DRY"):
    print("index-tail", len(out_tail.encode()))
    print("README", len(out_main.encode()))
    sys.exit(0)

p.write_text(out_tail, encoding="utf-8")
q.write_text(out_main, encoding="utf-8")
print("index-tail", len(out_tail.encode()))
print("README", len(out_main.encode()))
