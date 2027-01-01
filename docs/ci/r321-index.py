import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW320 = "| 320 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-320.md` | 索引两页接上第 319 行（补记页表行一百七十 → 一百七十一条、主索引份数句推到 Round 319 / 二百八十四份），「维护口径」这一轮未添；站点三页一笔：map 补第 319 行、到 103,742、表后句改到 319 并注明这一行是 R320 补的，now 四卡换 316–319、台账句到 `round-319.md` / 一百七十条 / 十一万八千四百六十八字节 / 第 319 行、到 21,787（连着五轮往短里走），首页 `Latest` 补 R319 一段、到 39,831；四份描述型台账分两支收口到 403,360；末者建档。这一轮顺手补了两处旧账，都不显眼：map 表后那串「第 N 行是 Round M 补的」里，第 296 行后面直接跳到第 298 行，第 297 行缺了几十轮没人发现（每轮只往串尾续一句、从不回头看中间），两段各补一句才把行号从 273 连到 319；`docs/reading-map.md` 里替另两份台账记的字节仍是 R150 前后的旧数 30,573 与 28,205，改成真数 54,739 与 43,383。 | index-tail 116,953 → 118,468、主索引 126,930 → 128,145 · `82a7af2`；map 102,731 → 103,742、now 21,811 → 21,787、index 39,254 → 39,831 · `a317df6`；核对单 53,821 → 54,739、短链总账 42,593 → 43,383 · `b8747e5`；阅读地图 83,895 → 84,754、导航审计 36,156 → 36,949 · `b40297e`；round-320 新建 3,163 · `2ceb686` |"

PARA320 = " Round 320 六笔数据，另补两处积了几十轮的旧账：`map.html` 表后那串「第 N 行是 Round M 补的」里第 297 行缺着，第 296 行直接跳到第 298 行，几十轮只往串尾续句、没人回头看中间，这一轮两段各补一句；`docs/reading-map.md` 里替核对单与短链总账记的字节还是 R150 前后的旧数 30,573 / 28,205，改成真数 54,739 / 43,383。索引两页到 118,468 / 128,145，站点三页到 103,742 / 21,787 / 39,831，十六页合计 403,360。教训照旧：凡断言整页出现几次，写「旧值 + k」。"

TROW320 = "| 320 | 2027-01-01 | [round-320.md](round-320.md) | 索引两页接上第 319 行：补记页 116,953 → 118,468、主索引 126,930 → 128,145、份数句到二百八十四份（`82a7af2`）；站点三页一笔，map 接上第 319 行、到 103,742，now 四卡换 316–319、到 21,787，首页补 R319 一段、到 39,831（`a317df6`），十六页合计 403,360；四份描述型台账分两支收口（`b8747e5` / `b40297e`），建档 3,163（`2ceb686`）；索引两页表行到一百七十一条。这一轮补上了 map 长串里一直缺的第 297 行，也把阅读地图里替别人记的两处旧字节改真。|"

# ---- 补记页 ----
tail_path = ROOT / "docs/rounds/index-tail.md"
OLD = tail_path.read_text()
TL = OLD.split("\n")
assert TL[178].startswith("| 319 | 站点 ") and TL[178].endswith(" |")
assert TL[179] == ""
assert OLD.count("| 319 |") == 1
TL.insert(179, ROW320)
NEW = "\n".join(TL)
assert NEW.count("| 320 |") == 1
assert NEW.count("| 319 |") == 1
assert NEW.split("\n")[179] == ROW320
assert NEW.split("\n")[180] == ""

# ---- 主索引 ----
idx_path = ROOT / "docs/rounds/README.md"
R0 = idx_path.read_text()
RL = R0.split("\n")
assert RL[18].startswith("Round 36 到 Round 319，共二百八十四份")
assert RL[18].endswith("十六页合计 401,730。")
RL[18] = RL[18].replace("Round 36 到 Round 319，共二百八十四份", "Round 36 到 Round 320，共二百八十五份", 1)
RL[18] = RL[18] + PARA320
assert RL[305].startswith("| 319 | 2027-01-01 |")
assert RL[305].endswith("|")
assert RL[306] == ""
assert R0.count("| 319 | 2027-01-01 |") == 1
RL.insert(306, TROW320)
R1 = "\n".join(RL)
assert R1.count("Round 36 到 Round 320，共二百八十五份") == 1
assert R1.count("| 320 | 2027-01-01 |") == 1
assert R1.count("| 319 | 2027-01-01 |") == 1
assert R1.split("\n")[306] == TROW320
assert R1.split("\n")[306].endswith("|")

print("index-tail", len(OLD.encode()), "->", len(NEW.encode()))
print("README", len(R0.encode()), "->", len(R1.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

tail_path.write_text(NEW)
idx_path.write_text(R1)
print("written")
