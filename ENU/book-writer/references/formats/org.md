# Org Documents and Manuscripts

## Headings, Links, and Drawers

- Use `* `, `** `, and so on at the start of a line for heading levels. Separate paragraphs with a blank line.
  Follow existing `#+TITLE:`, export options, include files, and heading properties. [Org syntax](https://orgmode.org/worg/org-syntax.html)
- Write links as `[[target][description]]`. A stable internal link such as `[[#install][安装小节]]` uses a unique `CUSTOM_ID` in the target heading's property drawer. [Org internal links](https://orgmode.org/manual/Internal-Links.html)
- Place a property drawer directly after its heading or planning line.
  An ordinary drawer holds metadata or notes between `:NAME:` and `:END:`. Check whether drawers export as required.
  [Org drawers](https://orgmode.org/manual/Drawers.html) [Org export settings](https://orgmode.org/manual/Export-Settings.html)

This Chinese example links “Quick Check” to the “Installation” section.

```org
#+TITLE: 使用手册
#+OPTIONS: d:nil

* 安装
:PROPERTIES:
:CUSTOM_ID: install
:END:

安装后运行 ~tool --version~ 查看版本。

* 快速检查

参见 [[#install][安装小节]]。
```

## Emphasis, Literal Text, and Chinese Boundaries

- Org uses `*加粗*` for bold, `/斜体/` for italic, `_下划线_` for underline, `=字面文本=` for verbatim text, and `~代码~` for code.
  Markers touch their contents. `org-emphasis-regexp-components` determines valid characters outside the markers.
  With Org 9.8.7 defaults, both `请先*检查*版本。` and `请先 *检查*，再继续。` retain their asterisks on export.
  Use ordinary spaces outside markers, as in `请先 *检查* 版本。`. Rephrase to avoid a space before full-width punctuation.
  [Org emphasis and monospace](https://orgmode.org/manual/Emphasis-and-Monospace.html) [Org syntax](https://orgmode.org/worg/org-syntax.html)
- `=...=` and `~...~` treat their contents literally. For example, `请保留 =**原文**= 的星号。` preserves the asterisks.
  If using a zero-width space to resolve ambiguity, test the project's Org version and check whether the exported text retains that character.
  Preserve the original characters in copyable commands, identifiers, and quotations. [Org escaping](https://orgmode.org/manual/Escape-Character.html)
- Use `#+BEGIN_EXAMPLE` and `#+END_EXAMPLE` for multiline literal examples.
  For source code, use `#+BEGIN_SRC` with a language name and close with `#+END_SRC`.
  Add a comma under Org's literal-block rules when an original line starts with `*`, `,*`, `#+`, or `,#+`. Check export or extraction.
  [Org literal examples](https://orgmode.org/manual/Literal-Examples.html)

```org
#+BEGIN_EXAMPLE
,* 这一行展示字面星号。
,#+TITLE: 这是示例内容
#+END_EXAMPLE

#+BEGIN_SRC python :exports code
print("你好")
#+END_SRC
```

## Validate with the Target Exporter

- Use the project's Emacs version, Org version, and export backend. Select a format with `C-c C-e` or run the project's batch command.
  Use `M-x org-lint` to help check the source.
- For syntax-only validation, this command exports HTML with Babel and its header argument processing disabled.
  `emacs -Q --batch 手册.org --eval "(progn (require 'ox-html) (let ((org-export-use-babel nil)) (org-html-export-to-html)))"`
- Check the output's contents hierarchy, Chinese emphasis, anchors, drawer visibility, and source code.
  For HTML syntax highlighting, check `htmlize.el` or the project's other highlighting setup.
  For PDF, check the LaTeX/PDF toolchain and Chinese typography.
  [Org export](https://orgmode.org/manual/Exporting.html) [Org code export](https://orgmode.org/manual/Exporting-Code-Blocks.html)
