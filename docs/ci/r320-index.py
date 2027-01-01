import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW319 = "| 319 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-319.md` | 索引两页接上第 318 行（补记页表行一百六十九 → 一百七十条、主索引份数句推到 Round 318 / 二百八十三份），「维护口径」这一轮未添；站点三页一笔：map 补第 318 行、到 102,731、表后句改到 318 并注明这一行是 R319 补的，now 四卡换 315–318、台账句到 `round-318.md` / 一百六十九条 / 十一万六千九百五十三字节 / 第 318 行、到 21,811（连着四轮往短里走），首页 `Latest` 补 R318 一段、到 39,254；四份描述型台账分两支收口到 401,730；末者建档。这一轮多修了两处结构：map 第六节那张排了三百一十八行的长表一直缺闭合标签（页内四处开、只三处合，浏览器自己兜住），末行之后补上一行；同页两段几乎一样的「表已排到第 N 行」说明，第二段一直差着一轮，两段一起推。 | index-tail 115,439 → 116,953、主索引 125,895 → 126,930 · `cd49ace`；map 101,779 → 102,731、now 21,860 → 21,811、index 38,705 → 39,254 · `38399b3`；核对单 52,352 → 53,821、短链总账 41,744 → 42,593 · `1a47560`；阅读地图 83,205 → 83,895、导航审计 35,434 → 36,156 · `f24a5bf`；round-319 新建 2,869 · `c7df5da` |"

PARA319 = " Round 319 六笔数据一次全中，另修了两处结构：`map.html` 第六节的轮次表排到三百一十八行却一直没有闭合标签（`<table` 四处、`</table>` 三处，浏览器自己兜住），在末行之后补上一行；同页两段几乎一样的「表已排到第 N 行」说明，历轮只按位置改上面那段、下面那段一直差着一轮，这一轮两段一起推。断言里的 pristine 计数又栽一回：猜的两处、真值一处，往后先 `grep -c` 现量。索引两页到 116,953 / 126,930，站点三页到 102,731 / 21,811 / 39,254，十六页合计 401,730。"

TROW319 = "| 319 | 2027-01-01 | [round-319.md](round-319.md) | 索引两页接上第 318 行：补记页 115,439 → 116,953、主索引 125,895 → 126,930、份数句到二百八十三份（`cd49ace`）；站点三页一笔，map 接上第 318 行、到 102,731，now 四卡换 315–318、到 21,811，首页补 R318 一段、到 39,254（`38399b3`），十六页合计 401,730；四份描述型台账分两支收口（`1a47560` / `f24a5bf`），建档 2,869（`c7df5da`）；索引两页表行到一百七十条。这一轮补上了 map 长表一直缺的闭合标签，也把两段表后句一起推到 318。|"

# ---- 补记页 ----
tail_path = ROOT / "docs/rounds/index-tail.md"
OLD = tail_path.read_text()
TL = OLD.split("\n")
assert TL[177].startswith("| 318 | 站点 ") and TL[177].endswith(" |")
assert TL[178] == ""
assert TL[177].count("| 319 |") == 0
n318_before = OLD.count("| 318 |")
TL.insert(178, ROW319)
NEW = "\n".join(TL)
assert NEW.count("| 319 |") == OLD.count("| 319 |") + 1
assert NEW.count("| 318 |") == n318_before
assert NEW.split("\n")[178] == ROW319
assert NEW.split("\n")[179] == ""

# ---- 主索引 ----
idx_path = ROOT / "docs/rounds/README.md"
R0 = idx_path.read_text()
RL = R0.split("\n")
assert RL[18].startswith("Round 36 到 Round 318，共二百八十三份")
assert RL[18].endswith("记进核对单。")
RL[18] = RL[18].replace("Round 36 到 Round 318，共二百八十三份", "Round 36 到 Round 319，共二百八十四份", 1)
RL[18] = RL[18] + PARA319
assert RL[304].startswith("| 318 | 2027-01-01 |")
assert RL[304].endswith("|")
assert R0.count("| 318 | 2027-01-01 |") == 1
RL.insert(305, TROW319)
R1 = "\n".join(RL)
assert R1.count("Round 36 到 Round 319，共二百八十四份") == 1
assert R1.count("| 319 | 2027-01-01 |") == 1
assert R1.count("| 318 | 2027-01-01 |") == 1
assert R1.split("\n")[18].count(PARA319) == 1

print("index-tail", len(OLD.encode()), "->", len(NEW.encode()))
print("README", len(R0.encode()), "->", len(R1.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

tail_path.write_text(NEW)
idx_path.write_text(R1)
print("written")
