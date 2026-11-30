# LaTeX Manuscripts

## Entry Point and Syntax

- Identify the main `.tex` file, document class, packages, engine, and bibliography tool.
  Follow the project's `\input` or `\include` structure and any existing CTeX, `xeCJK`, or other font setup.
  A new UTF-8 Chinese manuscript can use `ctexbook` and XeLaTeX with fonts available in the build environment.
- Match `\begin{...}` and `\end{...}`, close braces, and check math mode boundaries.
  Escape prose characters such as `%`, `&`, `_`, and `#` according to their use.
  `%` starts a comment, `&` separates columns in alignment environments, and `\\` usually breaks or ends a line.
  Use a blank line or `\par` for paragraphs. Preserve the contents of `\url{...}`, inline literals, math, and data environments according to their own rules.
- Place `\label{...}` after the corresponding heading command and figure or table labels after the relevant `\caption{...}`.
  Confirm label uniqueness and check resolved `\ref` values and citations against their lists.

The Chinese example exercises CTeX fonts, bold markup, a literal underscore, and a chapter reference.

```latex
\documentclass[fontset=fandol]{ctexbook}
\begin{document}
\chapter{安装与验证}\label{ch:install}
使用 Python 3 运行\textbf{版本检查}命令。
配置项 \texttt{build\_mode} 见第~\ref{ch:install} 章。
\end{document}
```

## Build and Check

- Check current settings before changing the engine, document class, or packages. Use the configured output directory.
- If `latexmk` is available, build from the main file's project location with the configured engine.
  For example, `latexmk -xelatex -halt-on-error -file-line-error -outdir=build main.tex`.
  Run the project's bibliography tool until references stabilize.
- Check the log for undefined references, missing glyphs, font errors, and conspicuous overflow.
  In the PDF, spot-check long tables, figure placement, formulas, page numbers, and Chinese paragraphs.

See the [CTeX manual](https://mirrors.ctan.org/language/chinese/ctex/ctex.pdf),
[LaTeX2ε source documentation](https://latex-project.org/help/documentation/source2e.pdf),
and [`latexmk` manual](https://tug.ctan.org/support/latexmk/latexmk.pdf).
