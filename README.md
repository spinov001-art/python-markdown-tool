# 📝 Python Markdown Tool

Convert Markdown to HTML, extract headings/links/TOC, validate links, and generate documentation — all from a single Python file with zero dependencies.

## Why?

- **Zero dependencies** — pure Python 3.7+ standard library
- **Markdown → HTML** — full CommonMark subset (headings, lists, code, links, images, tables)
- **TOC generator** — auto-generate table of contents from headings
- **Link extractor** — find all links, images, references
- **Link validator** — check for broken links (HTTP HEAD requests)
- **Batch processing** — convert entire directories of .md files

## Quick Start

```python
from markdown_tool import MarkdownTool

md = MarkdownTool()

# Convert to HTML
html = md.to_html("# Hello\n\nThis is **bold** and *italic*.")

# Generate TOC
toc = md.toc("# Intro\n## Setup\n### Config\n## Usage\n# FAQ")
# Returns: [{'level': 1, 'text': 'Intro'}, {'level': 2, 'text': 'Setup'}, ...]

# Extract all links
links = md.extract_links(open("README.md").read())
# Returns: [{'text': 'GitHub', 'url': 'https://github.com', 'line': 5}, ...]

# Validate links
broken = md.validate_links("README.md")
# Returns: [{'url': '...', 'status': 404, 'error': 'Not Found'}, ...]
```

## CLI Usage

```bash
# Convert file to HTML
python markdown_tool.py convert README.md -o output.html

# Generate TOC
python markdown_tool.py toc README.md

# Extract links
python markdown_tool.py links README.md

# Validate links
python markdown_tool.py validate README.md

# Batch convert
python markdown_tool.py batch docs/ -o html/
```

## Supported Markdown Features

- **Headings** (# to ######)
- **Bold** (`**text**`) and *Italic* (`*text*`)
- **Code blocks** (fenced with ```) and `inline code`
- **Links** and **images**
- **Unordered and ordered lists**
- **Blockquotes**
- **Horizontal rules**
- **Tables** (GFM)
- **Strikethrough** (`~~text~~`)

## Installation

```bash
git clone https://github.com/spinov001-art/python-markdown-tool.git
cd python-markdown-tool
python markdown_tool.py convert README.md
```

## Related Projects

- [python-http-client](https://github.com/spinov001-art/python-http-client) — Zero-dependency HTTP client
- [python-regex-tester](https://github.com/spinov001-art/python-regex-tester) — Interactive regex tester
- [awesome-python-devtools-2026](https://github.com/spinov001-art/awesome-python-devtools-2026) — 80+ Python developer tools

## Author

**Aleksej Spinov** — AI & Automation Engineer
- 🌐 [Portfolio](https://spinov001-art.github.io)
- 💻 [GitHub](https://github.com/spinov001-art) — 270+ open source repos
- 📧 spinov001@gmail.com

## License

MIT
