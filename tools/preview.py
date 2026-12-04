"""本地预览：把 Markdown 渲染成与 GitHub Pages 一致的静态页面。

用法：
    python tools/preview.py

生成 preview/index.html，直接在浏览器打开即可。
"""

from pathlib import Path
import re
import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "preview"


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


def main():
    config = load_config()
    front, source = split_front_matter(
        (ROOT / "index.md").read_text(encoding="utf-8")
    )
    body = markdown.markdown(
        source, extensions=["extra", "sane_lists", "toc"]
    )

    css = (ROOT / "assets" / "css" / "style.css").read_text(encoding="utf-8")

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
    html = html.replace("{{ page.title }}", front.get("title", "首页"))
    html = html.replace("{{ content }}", body)
    html = html.replace('<link rel="stylesheet" href="assets/css/style.css">', "<style>\n" + css + "\n</style>")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(html, encoding="utf-8")
    print("预览已生成：" + str(OUT / "index.html"))


if __name__ == "__main__":
    main()
