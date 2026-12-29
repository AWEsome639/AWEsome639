# Round 71 · 2026-12-30

## 改了什么

| 文件 | 前 | 后 | commit |
| --- | --- | --- | --- |
| `AWEsome639.github.io/stack.html` | 12306 | 12732 | `7bdb8b5d` / `1b0d7764` |
| `AWEsome639.github.io/repos.html` | 12338 | 12448 | `f47c8044` |

两页改的是同一件事：全站第四个入口 Colophon 还没在它们的页头与页尾出现。

### stack.html

1. nav 在 Repos 之后插一条 `Colophon`（同 index、map、colophon 自己一致的位次）。
2. 页尾链在「仓库地图」后加一条 `Colophon`。
3. §05 之后、footer 之前加一格 `figure.inline`：门架向内侧微启一道窄缝，缝后一小片薄荷绿（`VFVfL8VSZv`），注写“门禁到 §02 为止，门后这一格空着：它不验收过去，只验收下一轮”。

这页五节原本节节有图，此次补的不是第六节，是结页那一格：它以门禁那一节的意象收尾，把“验收”这个词从节内拉到整页外。

### repos.html

1. nav 在 Repos（带 `aria-current`）之后插一条 `Colophon`。
2. 页尾链在「全站地图」后加一条 `Colophon`。
3. 无新图——这页三张图已经覆盖入口、表、三条约定三处，再添一格只是重。

## 为什么

R69 把 map 与 colophon 自己接上了，R70 把目录追平；站内现在只剩 stack、repos、projects、gallery、essays 与 404 六页的页头不认识 colophon。这一轮先收两页，因为它们的页尾都只列四条链，最短，补上后两页从“只能从地图跳过去”变成“自己就能拐进去”。

## 踩的坑

stack 首推（`7bdb8b5d`）字节数 12732 对得上，但把「但这不耗误判断」打成了错的——“耽误”变“耗误”，两个常用字，等长。第二个 commit `1b0d7764` 整篇重推改回，回执 sha `9f10854a…` 与构造稿逐字相同。

这是第八次同类 farm：改动本身只有几行，但整篇 10KB+ 要手打一遍，长文里的常用词就会浮。判别手段只有一个——**回执 sha 不等于现算的 blob sha 就必须拉回 diff**，不能凭 `size` 收工。

## 复核

- 两页基准稿从 raw 拉取：`stack` 12306（`3511054a…`）、`repos` 12338（`cf6071cc…`），与台账一致后动手。注意 `repos` 的 §03 末句仍是 R63 误写的「将」，本轮**原字未动**（约定 19）。
- `stack` 构造稿 `9f10854a…`，最终回执 sha 逐字相同、`size` 12732；按 commit `1b0d7764` 拉回 `diff` **BYTE_SAME**。
- `repos` 构造稿 `5a069c98…`，回执 sha 逐字相同、`size` 12448；按 commit `f47c8044` 拉回 `diff` **BYTE_SAME**。
- 线上 `/stack.html` 200、`/repos.html` 200、`/colophon.html` 200。

## 本轮生图

1 张（`VFVfL8VSZv`，2048×1152）：深炭蓝底，左侧一扇十根细杆为主的栏杆门，门扇向内微启一道窄缝，缝后地面与空气里透出一小片薄荷绿，右侧大片留白。落 stack §05 后，本地备到 `covers/VFVfL8VSZv.png`（2518402 字节）。`covers/` 现 112 个文件。

## commit 表

| 短 SHA | 说明 |
| --- | --- |
| `7bdb8b5d` | stack：nav 与页尾接出 Colophon，页末补门后一格（含一处词误） |
| `1b0d7764` | stack：复原「不耗误判断」为「不耽误判断」 |
| `f47c8044` | repos：nav 与页尾接出 Colophon |
| 本轮此文件 | `round-71.md` |

## 待办池（变动）

- 划掉：stack、repos 两页的 nav 与页尾不认 colophon。
- 仍在：`writing.html`（29436，脚本生成）与四篇 essay 页缺 twitter 三项；主台账 `optimization-log.md` R36–R71 未写入、图片底库标题仍写 83；归档第一步（24155 字节）；主页 README「🕒 每一小时」写每小时而实际十五分钟、首排「Map-13 pages」徽章过期；`projects`、`gallery`、`essays`、`404` 四页 nav 未指向 colophon，`map.html` 的页尾也未含 colophon 链。
- blocked：私有仓 `cad2bim-final` 缺 description（MCP 无此接口，连续 52 轮）。

## 下一轮

`projects.html`（16649）与 `gallery.html`（34822）的 nav 各插一条 Colophon。gallery 体量大，单独占一 commit，不与守住字节的 projects 混在一起推。

> 外链声明：页内所有图片均为 `aka.doubaocdn.com` 签名短链，有效期约 30 天，到期需逐张替换。
