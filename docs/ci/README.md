# `docs/ci/` · 载荷与 runner

这份目录存的不是工作流，而是工作流要跑的那段代码。中间隔着两仓两处的分工，先说清位置：

| 位置 | 是什么 | 会不会自己跑 |
| --- | --- | --- |
| `docs/ci/<round>-<name>.py`（本仓） | 载荷：断言加改动 | 不会，`docs/` 不在 workflows 扫描范围 |
| `ci/<round>-<name>.py`（站点仓） | 同上，路径短一截 | 不会 |
| `.github/workflows/<round>-run-<name>.yml` | runner：取载荷、执行、提交、推送 | 会，`on: push` 盯的就是它自己 |

## 为何拆成两层

`.github/workflows/` 下的任何 yml 都会被 GitHub 当成工作流，推上去就扫。把载荷也放那里，等于每改一次改动，白跑一次空提交——R291 栽过这一跤，三支 yml 里也揣着载荷，推一次就触发一次。放到 `docs/ci/` 或 `ci/` 下，它就是纯文本，改多少次都不动 runner。

## 载荷怎么写

三段，顺序不能换：

1. **尺子**：`size(p)` 与 `sha1(p)`，取字节数与内容 sha1；后者用 `hashlib` 现算，与 `git ls-tree` 报的 blob 哈希不是一回事。
2. **EXPECT**：`{路径: (字节数, 内容 sha1)}`。先断言再动笔，尺寸或 sha 任一不等即停——错了就停，比写一半再报错更好收。
3. **OPS**：`{路径: [(旧串, 新串), …]}`。每处改动先数一遍，`count` 必须等于一，零处或多处都当场断言；长段落一律手写唯一短子串，不用 `difflib` 整行回显。

写尾一律是 `write_text(s, encoding='utf-8')`，不碰二进制——PNG 过不了这条路，图只能用 CDN 短链热链。

## runner 怎么读

```yaml
on:
  push:
    paths:
      - '.github/workflows/<round>-run-<name>.yml'
permissions:
  contents: write
```

`apply` 段只有两行：`pathlib.Path('docs/ci/<name>.py').read_text()` 取文件，`exec(compile(…, 'payload', 'exec'))` 执行。R292 那时载荷还套着 `python3 - <<'PY'` 外壳，runner 要在文里切 here-doc、逐行剥十格；剥错一格就是 `IndentationError`。改成纯 `.py` 之后，剥缩进整步没了，本机 `python3` 跑的与 Actions 跑的也是同一份字节。

此后四句缺一不可：`git config user.name`、`user.email`、`git add -A`、`commit`（带上 `|| echo 'nothing to commit'`）、`push`。R292 漏了这四句，回执绿灯、仓里一笔未多——改动停在 runner 的工作副本里，跑完即散。判有没有落地只认一条：`git log` 里那笔数据提交在不在。

推前再套三回重试：

```
for i in 1 2 3; do git push && break; sleep 5; git pull --rebase origin main; done
```

两支 runner 同刻落地时，后到的那支不套这段会因 non-fast-forward 失败；`pull --rebase` 能让两笔改动各自归位。

## 推上去之后核什么

1. 取回载荷与本地稿 `cmp`——逐字节相等才往下看，这是唯一能把「誊写错了但尺寸刚好对上」这种偶合排掉的步。
2. 等 `git log` 里出现那笔数据提交。
3. `git ls-tree -l FETCH_HEAD <path>` 量字节，与干跑的输出比。
4. 回执里的 `content.size` 与本机 `wc -c` 相等，是字节全等的旁证；差一字节多半是末尾换行的有无。

## 目录分属两仓

主页仓用 `docs/ci/`，站点仓用 `ci/`。这两处名字不同不是随手定的：站点仓根下本就有一堆 `.html`，`docs/` 让位给正文；主页仓的 `ci/` 曾被上几代的 `docs/` 结构漱掉。写 runner 时路径务必对仓，写错就先报 `FileNotFoundError`，看着像数据问题，其实是路径。

## 一轮的典型节奏

载荷先入库，再入库 runner；runner 一落完就自己开工，一轮里可以并行两支、也可以串行四支。改动之间有依赖时（台账要写页面新字节、页面要写索引新字节）必须串行：先落前一笔、量到真数、再编排后一笔；把「改后」当「改前」猜着写，注定要重推一轮。
