# Markdown Documents and Manuscripts

- Identify the project's dialect and entry point, such as CommonMark, GFM, Pandoc Markdown, MyST, MkDocs, or mdBook.
  Follow existing directories, paths, YAML metadata, and extension syntax.
  Check tables, footnotes, math, admonitions, references, inline HTML, and heading anchors in the target renderer.
- Write ATX headings like `## 安装与验证` with a space between the marker and the text.
  Match opening and closing fences. To show source containing three backticks, use a longer outer fence or a suitable tilde fence.
  After editing nested lists, render the result to check indentation and which list item contains each code block.
- Keep emphasis and strong emphasis delimiters flush with the text, as in `*强调*` and `**加粗**`.
  The mixed-language example `请阅读 **安装说明** 再运行 Python 3。` leaves spaces around the bold span.
  CommonMark applies different boundary rules to `*` and `_`. Use inline code to preserve identifiers containing underscores.
- Use the project's table of contents or build manifest to determine chapter order. Use relative paths for cross-page links.
  After reordering, check links, anchors, images, contents, and generated chapter titles in the output.
  For a single file, render HTML with the target dialect and spot-check key passages.

See [CommonMark emphasis rules](https://spec.commonmark.org/0.31.2/#emphasis-and-strong-emphasis).

## Markdown for Agents

Organize sections by task and wrap long paragraphs at natural boundaries. Use lists for steps and tables for short mappings.
Wrapping helps scanning. Removing repetition and loading only relevant references reduce the amount of text read.
Keep links, table rows, inline markup, and fences intact, and preserve meaningful line breaks in code and examples.
