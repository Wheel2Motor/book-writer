# Typst Manuscripts

## Entry Point and Syntax

- Identify the main `.typ` file, template entry point, chapter includes, asset directory, and dependency versions.
  Follow existing `#set` and `#show` rules. The main file, template, or project script determines chapter order.
- In markup, `*重要*` sets strong text, `_强调_` applies emphasis, and `= 标题` creates a level-one heading.
  `#` starts code within markup. Code can contain a markup block in `[...]`.
  Escape literal characters according to the current mode, such as `\#` in prose. Write variables and literal text in math according to their meaning.
- Attach labels to their elements and use `@label` to reference them in prose.
  Enable numbering for the target level and check references and the table of contents.
  The Chinese example uses `Noto Serif SC`. Substitute a font already used by the project if appropriate.

```typst
#set text(lang: "zh", font: ("Libertinus Serif", "Noto Serif SC"))
#set heading(numbering: "1.1")

= 安装与验证 <install>
启动 Python 3 并运行 *版本检查* 命令。

参见 @install 中的操作说明。
```

## Build and Check

- Resolve relative paths such as `#include "chapters/intro.typ"` from the file that contains them.
  Assets must be in the build's project root. If an entry point in a subdirectory needs assets above it, set the project root in configuration or run `typst compile --root . src/main.typ build/book.pdf`.
- From the project root, build with `typst compile main.typ build/book.pdf` or the project's existing command.
  Use the configured output directory. Review errors and font warnings, then check contents, heading numbers, references, code examples, and formulas.
- Use `typst fonts --variants` to check available Chinese fonts and styles.
  Spot-check whether bold and italic are distinguishable, especially where font fallback occurs.

See [Typst syntax](https://typst.app/docs/reference/syntax/),
[paths and project roots](https://typst.app/docs/reference/foundations/path/),
and [font configuration](https://typst.app/docs/reference/text/text/#parameters-font).
