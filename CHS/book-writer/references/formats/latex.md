# LaTeX 书稿

## 入口与语法

- 确认主 `.tex`、文档类、宏包、引擎和参考文献工具。
  沿用 `\input` 或 `\include` 的组织方式，以及 CTeX、`xeCJK` 等既有字体方案。
  新建 UTF-8 中文书稿可用 `ctexbook` 和 XeLaTeX，选用构建环境可用的字体。
- 检查 `\begin{...}` 与 `\end{...}` 成对，花括号闭合，数学模式边界清楚。
  正文里的 `%`、`&`、`_`、`#` 等按用途转义。
  `%` 引入注释，`&` 在对齐环境中分列，`\\` 通常换行或结束当前行。
  分段用空行或 `\par`。`\url{...}`、行内字面量、数学和数据环境各按其规则保留内容。
- `\label{...}` 放在对应标题命令后，图表标签放在对应的 `\caption{...}` 后。
  确认标签唯一，实际 `\ref`、引用条目与清单一致。

```latex
\documentclass[fontset=fandol]{ctexbook}
\begin{document}
\chapter{安装与验证}\label{ch:install}
使用 Python 3 运行\textbf{版本检查}命令。
配置项 \texttt{build\_mode} 见第~\ref{ch:install} 章。
\end{document}
```

## 构建与检查

- 更改引擎、文档类或宏包前，核对项目设置。输出目录沿用项目配置。
- 有 `latexmk` 时，从主文件所在项目位置用现有引擎构建。
  例如 `latexmk -xelatex -halt-on-error -file-line-error -outdir=build main.tex`。
  使用项目的参考文献工具，直至引用稳定。
- 查日志中的未定义引用、缺字、字体错误和明显溢出。
  抽看 PDF 的长表、图位置、公式、页码和中文段落。

参考 [CTeX 宏集手册](https://mirrors.ctan.org/language/chinese/ctex/ctex.pdf)、
[LaTeX2ε 源码说明](https://latex-project.org/help/documentation/source2e.pdf)、
[`latexmk` 手册](https://tug.ctan.org/support/latexmk/latexmk.pdf)。
