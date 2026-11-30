# Document Formats and Chinese–English Typography

Start with the project's entry point, nearby source files, and build command.
Use the extension to select a reference, then check the project's parser, extensions, versions, and styles.

| Source or project | Read as needed |
| --- | --- |
| `SKILL.md`, a skill directory, or `agents/openai.yaml` | [Skill Instructions and Resources](formats/skill.md) |
| `.rst`, Sphinx `conf.py`, or a Sphinx document tree | [Sphinx and reStructuredText](formats/sphinx-rst.md) |
| `.org` or Org export | [Emacs Org](formats/org.md) |
| `.md`, a Markdown manuscript, or a documentation site | [Markdown](formats/markdown.md) |
| `.typ` or a Typst manuscript | [Typst](formats/typst.md) |
| `.tex` or a multi-file LaTeX manuscript | [LaTeX](formats/latex.md) |

- For Sphinx projects using MyST or another Markdown parser, use the configured Markdown dialect.
- In mdBook, confirm the source directory from `book.toml` and the chapter list.
- To set up a project, organize chapters, add configuration, or fix builds, read [Documentation Project Setup](project-setup.md).

## Text Spacing and Syntax Boundaries

- In new or revised Chinese prose, default to one ASCII space between Han characters and adjacent English words or numbers.
  Examples include `使用 Python 3 编译` and `在第 2 章阅读 Org 文档`.
  Chinese punctuation usually sits flush with the text. Follow established project style for spacing, quantities, units, and terminology.
- In rST and Org, keep inline delimiters flush with their contents. An ASCII space outside the delimiter is the safest boundary next to Han characters.
  For example, `请将 *配置文件* 放在项目根目录。` marks “configuration file.”
  Check the format reference for line boundaries, punctuation, and escapes.
- Adjust spacing by paragraph or in explanatory table cells. Avoid global replacements across the source.
  Preserve commands, code blocks, inline code, link targets, paths, filenames, math source, attributes, labels, YAML values, table data, and verbatim quotations.
- Markdown, Typst, and LaTeX have separate markup, escaping, and typography rules.
  After changing adjacent characters, check the rendered text, emphasis scope, and link destinations.
  Verify Chinese fonts, sizes, and styling in the final output.

For conversion or screenshots, read [Builds, Screenshots, and Format Conversion](document-tools.md).
