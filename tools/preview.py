"""本地预览：把 Markdown 渲染成与 GitHub Pages 一致的静态页面。

支持多主题：改 _config.yml 的 theme 字段即可切换。
同时生成 preview/themes/ 下所有主题的预览，方便对比。

用法：
    python tools/preview.py

生成：
    preview/index.html              当前主题（theme 字段指定）
    preview/themes/<theme>.html     各主题预览
"""

from pathlib import Path
import re
import shutil
import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "preview"
THEMES = ["classic", "ink", "nju", "journal"]


def load_config():
    config = {}
    for line in (ROOT / "_config.yml").read_text(encoding="utf-8").splitlines():
        if line.startswith(" "):
            continue
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if match:
            value = match.group(2).strip().strip('"').strip("'")
            config[match.group(1)] = value
    return config


def split_front_matter(text):
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            front = {}
            for line in parts[1].splitlines():
                match = re.match(r"^([\w-]+):\s*(.*)$", line.strip())
                if match:
                    front[match.group(1)] = match.group(2).strip()
            return front, parts[2].lstrip("\n")
    return {}, text


def load_css(theme):
    if theme == "classic":
        path = ROOT / "assets" / "css" / "style.css"
    else:
        path = ROOT / "assets" / "css" / "themes" / (theme + ".css")
    return path.read_text(encoding="utf-8")


def render_news(limit):
    """读取 _news/ 下所有 md，按 date 倒序取前 limit 条，返回列表 markdown。"""
    news_dir = ROOT / "_news"
    if not news_dir.exists():
        return ""
    items = []
    for path in news_dir.glob("*.md"):
        front, body = split_front_matter(
            path.read_text(encoding="utf-8")
        )
        date = front.get("date", "")
        if date:
            label = date[:7].replace("-", ".")
            items.append((date, label, body.strip()))
    items.sort(key=lambda x: x[0], reverse=True)
    items = items[:limit]
    lines = []
    for _, label, body in items:
        text = " ".join(
            line.strip() for line in body.splitlines() if line.strip()
        )
        lines.append("- **[%s]** — %s" % (label, text))
    return "\n".join(lines)


def render(html_template, css):
    html = html_template.replace("__CSS__", "<style>\n" + css + "\n</style>")
    return html


def main():
    config = load_config()
    front, source = split_front_matter(
        (ROOT / "index.md").read_text(encoding="utf-8")
    )
    try:
        limit = int(config.get("news_limit", "5"))
    except ValueError:
        limit = 5
    source = source.replace("{% include news.html %}", render_news(limit))
    body = markdown.markdown(
        source, extensions=["extra", "sane_lists", "toc"]
    )

    html = (ROOT / "_layouts" / "default.html").read_text(encoding="utf-8")

    def conditional(match):
        key, yes, no = match.group(1), match.group(2), match.group(3)
        return yes if config.get(key, "").strip() else no

    html = re.sub(
        r"\{% if site\.(\w+) %\}(.*?)\{% else %\}(.*?)\{% endif %\}",
        conditional,
        html,
        flags=re.S,
    )
    for key, value in config.items():
        html = html.replace("{{ site.%s }}" % key, value)
    html = html.replace("{{ page.title }}", front.get("title", "Home"))
    html = html.replace("{{ content }}", body)
    html = html.replace(
        '<link rel="stylesheet" href="assets/css/themes/'
        + config.get("site_theme", "classic")
        + '.css">',
        "__CSS__",
    )

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "themes").mkdir(parents=True, exist_ok=True)

    images_src = ROOT / "images"
    if images_src.exists():
        images_dst = OUT / "images"
        if images_dst.exists():
            shutil.rmtree(images_dst)
        shutil.copytree(images_src, images_dst)

    current = config.get("site_theme", "classic") or "classic"
    pages = []
    for theme in THEMES:
        css = load_css(theme)
        page = render(html, css)
        (OUT / "themes" / (theme + ".html")).write_text(page, encoding="utf-8")
        pages.append(theme)
        if theme == current:
            (OUT / "index.html").write_text(page, encoding="utf-8")

    if current not in THEMES:
        css = load_css(current)
        (OUT / "index.html").write_text(render(html, css), encoding="utf-8")
        pages.append(current)

    print("当前主题：" + current)
    print("已生成：" + str(OUT / "index.html"))
    print("全部主题预览：" + ", ".join(pages))


if __name__ == "__main__":
    main()
