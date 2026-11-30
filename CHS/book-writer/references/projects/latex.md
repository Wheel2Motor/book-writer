# 配置 LaTeX 多文件书稿

- 已有项目沿用构建脚本、编辑器配置或 CI，确定主文件、文档类、编译引擎、宏包和文献工具。
- 新建中文书稿可用 `ctexbook` 配 XeLaTeX。下例需要 CTeX 宏集和 Fandol 字体。 [CTeX 开发者文档](https://ctan.org/pkg/ctex)

## 最小目录和入口

```text
latex-book/
├── main.tex
├── preamble.tex
└── chapters/
    └── intro.tex
```

`main.tex` 管理全书顺序，`preamble.tex` 放跨章共用配置。

```latex
\documentclass[fontset=fandol]{ctexbook}
\input{preamble}

\begin{document}
\frontmatter
\maketitle
\tableofcontents
\mainmatter
\input{chapters/intro}
\end{document}
```

```latex
% preamble.tex
\usepackage{graphicx}
\title{编写手册}
\author{编辑组}
```

```latex
% chapters/intro.tex
\chapter{开始使用}\label{ch:intro}
使用 Python 3 核对示例配置。第\ref{ch:intro}章介绍了起步步骤。
```

## 编译和验收

- 新增章节后，把源文件加入 `main.tex`。使用 `\include` 的项目还需核对 `\includeonly`。
- 配图可放 `figures/`，用从项目根可解析的路径引用。
- 从主文件所在的项目根运行以下命令。 [latexmk 手册](https://tug.ctan.org/support/latexmk/latexmk.pdf)

  `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex`

- 打开 `build/main.pdf`，检查目录、引用与中文字体。查看日志中的缺字、未定义引用、缺失宏包及资源错误。

## 参考文献

- `biblatex` 项目用 `\addbibresource{...}` 接入数据库，在正文用引文命令，在目标位置调用 `\printbibliography`。 [biblatex 手册](https://ctan.org/pkg/biblatex)
  - 构建环境须具备项目配置的后端。
- 传统 BibTeX 项目沿用 `\bibliographystyle` 和 `\bibliography`。
