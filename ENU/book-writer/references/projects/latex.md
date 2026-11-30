# Set Up a Multi-File LaTeX Manuscript

- For an existing project, follow its build scripts, editor settings, or CI to identify the main file, document class, engine, packages, and bibliography tool.
- For a new Chinese manuscript, use `ctexbook` with XeLaTeX. The example requires CTeX and the Fandol fonts, and keeps Chinese body text to exercise CJK typesetting. [CTeX documentation](https://ctan.org/pkg/ctex)

## Minimal Layout and Entry Point

```text
latex-book/
├── main.tex
├── preamble.tex
└── chapters/
    └── intro.tex
```

`main.tex` sets the book's order. `preamble.tex` holds settings shared across chapters.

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
\title{Writing Handbook}
\author{Editorial Team}
```

```latex
% chapters/intro.tex
\chapter{Getting Started}\label{ch:intro}
使用 Python 3 核对示例配置。第\ref{ch:intro}章介绍了起步步骤。
```

## Compile and Verify

- Add new chapter files to `main.tex`. For projects that use `\include`, also check `\includeonly`.
- You can store figures in `figures/` and reference them with paths that resolve from the project root.
- Run the following command from the project root containing the main file. [latexmk manual](https://tug.ctan.org/support/latexmk/latexmk.pdf)

  `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex`

- Open `build/main.pdf`. Check the table of contents, references, and Chinese fonts. Inspect the log for missing glyphs, undefined references, missing packages, and asset errors.

## Bibliography

- With `biblatex`, add the database using `\addbibresource{...}`. Cite sources in the text and call `\printbibliography` where the bibliography belongs. [biblatex manual](https://ctan.org/pkg/biblatex)
  - Make sure the configured bibliography backend is available in the build environment.
- For traditional BibTeX projects, keep using `\bibliographystyle` and `\bibliography`.
