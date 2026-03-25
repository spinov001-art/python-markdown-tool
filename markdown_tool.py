"""
Markdown tool — convert, extract TOC, validate links. Zero dependencies.
"""

import re
import sys
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from pathlib import Path


class MarkdownTool:
    def to_html(self, text: str) -> str:
        lines = text.split("\n")
        html = []
        in_code = False
        in_list = False

        for line in lines:
            # Code blocks
            if line.strip().startswith("```"):
                if in_code:
                    html.append("</code></pre>")
                    in_code = False
                else:
                    lang = line.strip()[3:]
                    html.append(f'<pre><code class="language-{lang}">' if lang else "<pre><code>")
                    in_code = True
                continue
            if in_code:
                html.append(line)
                continue

            # Close list if needed
            if in_list and not re.match(r"^[\s]*[-*\d.]", line) and line.strip():
                html.append("</ul>")
                in_list = False

            # Headings
            m = re.match(r"^(#{1,6})\s+(.+)", line)
            if m:
                level = len(m.group(1))
                text_content = self._inline(m.group(2))
                slug = re.sub(r"[^\w-]", "", m.group(2).lower().replace(" ", "-"))
                html.append(f'<h{level} id="{slug}">{text_content}</h{level}>')
                continue

            # HR
            if re.match(r"^[-*_]{3,}\s*$", line):
                html.append("<hr>")
                continue

            # Blockquote
            if line.startswith(">"):
                html.append(f"<blockquote>{self._inline(line[1:].strip())}</blockquote>")
                continue

            # Unordered list
            m = re.match(r"^[\s]*[-*+]\s+(.+)", line)
            if m:
                if not in_list:
                    html.append("<ul>")
                    in_list = True
                html.append(f"<li>{self._inline(m.group(1))}</li>")
                continue

            # Paragraph
            if line.strip():
                html.append(f"<p>{self._inline(line)}</p>")
            else:
                html.append("")

        if in_list:
            html.append("</ul>")
        return "\n".join(html)

    def _inline(self, text: str) -> str:
        # Bold
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        # Italic
        text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
        # Strikethrough
        text = re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)
        # Code
        text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
        # Images
        text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', text)
        # Links
        text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
        return text

    def toc(self, text: str):
        headings = []
        for line in text.split("\n"):
            m = re.match(r"^(#{1,6})\s+(.+)", line)
            if m:
                headings.append({"level": len(m.group(1)), "text": m.group(2).strip()})
        return headings

    def extract_links(self, text: str):
        links = []
        for i, line in enumerate(text.split("\n"), 1):
            for m in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", line):
                links.append({"text": m.group(1), "url": m.group(2), "line": i})
        return links

    def validate_links(self, filepath: str, timeout: int = 5):
        text = Path(filepath).read_text()
        links = self.extract_links(text)
        broken = []
        for link in links:
            url = link["url"]
            if not url.startswith("http"):
                continue
            try:
                req = Request(url, method="HEAD", headers={"User-Agent": "markdown-tool/1.0"})
                resp = urlopen(req, timeout=timeout)
                if resp.status >= 400:
                    broken.append({"url": url, "status": resp.status})
            except HTTPError as e:
                broken.append({"url": url, "status": e.code, "error": str(e)})
            except (URLError, Exception) as e:
                broken.append({"url": url, "status": 0, "error": str(e)})
        return broken


if __name__ == "__main__":
    md = MarkdownTool()
    if len(sys.argv) < 3:
        print("Usage: python markdown_tool.py <command> <file>")
        print("Commands: convert, toc, links, validate")
        sys.exit(1)

    cmd, filepath = sys.argv[1], sys.argv[2]
    text = Path(filepath).read_text()

    if cmd == "convert":
        out = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == "-o" else None
        html = md.to_html(text)
        if out:
            Path(out).write_text(html)
            print(f"Converted to {out}")
        else:
            print(html)
    elif cmd == "toc":
        for h in md.toc(text):
            indent = "  " * (h["level"] - 1)
            print(f"{indent}- {h['text']}")
    elif cmd == "links":
        for link in md.extract_links(text):
            print(f"  L{link['line']}: [{link['text']}]({link['url']})")
    elif cmd == "validate":
        broken = md.validate_links(filepath)
        if broken:
            for b in broken:
                print(f"  BROKEN: {b['url']} ({b.get('status', '?')})")
        else:
            print("All links OK!")
