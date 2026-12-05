# 个人学术主页

基于 Jekyll 的静态个人主页。所有正文都用 Markdown 写，GitHub Pages 会自动构建，无需服务器。

**多主题**：改 `_config.yml` 里的 `site_theme` 一行即可换风格，无需改正文或样式文件。内置四套主题：`classic`（蓝白学术，默认）、`ink`（黑白极简）、`nju`（紫金）、`journal`（衬线学术）。本地运行 `python tools/preview.py` 会一次性生成全部主题预览到 `preview/themes/`。

## 文件结构

```
homepage/
├── _config.yml               站点信息 + site_theme（换主题改这里）
├── _layouts/default.html     页面外壳（一般不用改）
├── index.md                  主页正文，你要改的主要是这个文件
├── _data/news.yml            News 列表，每行一条，最新的放最上面
├── _includes/news.html       读取 News 的片段（一般不用改）
├── assets/css/style.css      默认样式占位（classic 副本）
├── assets/css/themes/*.css   四套主题样式
├── images/                   放照片和项目截图
├── tools/preview.py          本地预览脚本
└── README.md                 本说明
```

## 日常修改

页面按顶尖学者主页的经典结构组织，章节顺序：About / Research interests / News / Selected projects / Selected publications / Students / Teaching / Academic service / Awards and honors。`##` 标题会自动生成导航锚点。

已填入的确定信息（来自南京大学软件学院公开主页）：身份与研究方向、招生名额、26 篇论文（2023–2026）、5 门课程、期刊审稿与会议 PC 列表。仍为 `[占位符]`、需要你自己补的部分：个人教育背景、News 动态、Projects、学生名单、Awards。

**改正文**：编辑 `index.md`，只写 Markdown。例如：

```markdown
## News

- **2026.09** — Paper accepted at NeurIPS 2026.
```

**换主题**：编辑 `_config.yml` 的 `site_theme`，可选 `classic` / `ink` / `nju` / `journal`。改完推送即可，GitHub Pages 上的 Jekyll 会按这个字段加载对应 CSS。想加新主题，在 `assets/css/themes/` 放一个 `<名字>.css`，再把名字加进 `tools/preview.py` 顶部的 `THEMES` 列表。

**更新 News**：不用改 `index.md`，只编辑一个文件 `_data/news.yml`。每行一条新闻，**最新的写在最上面**：

```yaml
- "**2026.12** — Paper accepted at NeurIPS 2026. [arXiv](https://arxiv.org/)"
- "**2026.09** — Gave an invited talk at ICSE 2026."
```

加新闻就是在列表顶部加一行；删旧新闻就删掉对应行。页面只显示最上面 N 条，N 由 `_config.yml` 的 `news_limit` 控制（当前 5）。日期和正文写成一行 Markdown，链接直接用 `[文字](网址)`。本地预览脚本读的是同一个文件，双击 `preview.bat` 即可看到效果。

**改个人信息**：编辑 `_config.yml` 里的 `name`、`name_second`、`position`、`affiliation`、`email`、`office`、`scholar`、`dblp`、`homepage`、`updated`。

**加照片**：把照片放进 `images/`，然后在 `_config.yml` 里设置 `photo: images/photo.jpg`。留空时页面显示占位方块。

**加其他图片**：在 `index.md` 里写 `![说明](images/your-image.jpg)`。

## 本地预览

不需要 Ruby，只要 Python 3 和 `markdown` 库：

```bash
pip install markdown
python tools/preview.py
```

本机已配好隔离环境，可直接运行：

```bash
C:/Users/lchen/.workbuddy/binaries/python/envs/default/Scripts/python.exe tools/preview.py
```

然后用浏览器打开 `preview/index.html`。改完 `index.md` 重新运行一次即可。

## 部署到 GitHub Pages

仓库 `chenlin-nju/chenlin-nju.github.io` 已存在（Public，默认分支 `main`），里面目前只有 GitHub 自动生成的 `README.md` 和 `_config.yml`（Cayman 主题），会被本站文件覆盖。

在 `homepage/` 目录执行：

```bash
git init
git add .
git commit -m "Build personal homepage"
git branch -M main
git remote add origin https://github.com/chenlin-nju/chenlin-nju.github.io.git
git push -u origin main
```

如果推送时 remote 已存在，先执行 `git remote remove origin` 再重加；如果提示远端有本地没有的文件，用 `git pull origin main --allow-unrelated-histories` 合并后再推。

然后打开仓库页面 → **Settings** → **Pages** → Build and deployment，Source 选 **Deploy from a branch**，Branch 选 `main`、目录选 `/ (root)`，点 Save。等 1–2 分钟，访问 `https://chenlin-nju.github.io`。

以后每次改完内容：

```bash
git add .
git commit -m "Update homepage"
git push
```

## 上线前检查清单

- [x] `_config.yml`：姓名、职位、院系、邮箱、办公室、Scholar / DBLP / 官方主页链接（已按公开资料填好，核对即可）
- [x] `index.md`：研究方向、招生、26 篇论文、课程、学术服务（已按公开资料填好，核对即可）
- [ ] `index.md`：补齐 About 的教育背景、News 动态、Projects、学生名单、Awards
- [ ] `images/`：如需照片，放入并在 `_config.yml` 的 `photo` 字段引用
- [ ] 把 Projects 里的 `#` 占位链接换成真实 URL；核对 2027 年招生信息是否仍有效

## 常见问题

**推送后页面没更新**：GitHub Pages 构建通常要 1–2 分钟；超过 10 分钟去仓库 Actions 标签看是否构建失败。

**想用自定义域名**：在仓库根目录加一个名为 `CNAME` 的文件，内容写你的域名；再到域名服务商把 DNS 的 CNAME 指向 `你的用户名.github.io`。

**不想暴露邮箱**：在 `_config.yml` 里改成图片邮箱或表单链接，`index.md` 里不要写明文邮箱。
