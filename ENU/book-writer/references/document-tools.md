# Builds, Screenshots, and Format Conversion

## Build and Preview

1. Identify the entry point and target output. Prefer the project's existing build command. Put verification output in a build or temporary directory, and record the command and result. [Document formats](document-formats.md)
2. Check changed headings, links, figures, tables, Chinese text, and inline markup in the HTML or PDF. For rST or Org, inspect the HTML elements to confirm that emphasis rendered.
3. After reorganizing the content, recheck the table of contents, previous and next navigation, and cross-page references.

## Screenshots

- Capture HTML with Playwright and Chromium, or select an installed Chrome or Edge browser. HTML previews load offline. Keep the required styles, fonts, and images available locally.
- Capture PDF pages with PyMuPDF. Choose a new PNG path in an existing parent directory. [Screenshot script](../scripts/capture_preview.py)

Run these commands from the skill directory. In another workspace, use the actual script, input, and output paths.

```sh
uv run --no-project --with playwright python scripts/capture_preview.py site/index.html qa/index.png --full-page
uv run --no-project --with pymupdf python scripts/capture_preview.py build/book.pdf qa/page-2.png --page 2 --dpi 144
```

- If Chromium is missing, run `uv run --no-project --with playwright python -m playwright install chromium` or select an installed browser with an option such as `--browser-channel msedge`.
- Check the project's environment for missing dependencies. If a temporary installation fails, use `python -m venv` to create an isolated environment and `python -m pip install` to install the required packages there.
- Run the script in the same environment. On Windows, the virtual environment's interpreter is at `Scripts/python.exe`.

## Pandoc Conversion

- Convert specified files or chapters that share one format. Check chapter order, input and output formats, the Markdown dialect, and the Pandoc version. The script writes one output file or writes to standard output. [Pandoc conversion script](../scripts/convert_document.py)
- Try the native build first when the project uses templates, macros, roles, navigation, numbering, or indexes. For PDF, use the native toolchain or configure a Pandoc PDF engine.

```sh
python scripts/convert_document.py intro.org -o qa/intro.md
python scripts/convert_document.py intro.md chapter-2.md -f commonmark -t html -o qa/book.html --standalone
uv run --no-project --with pypandoc-binary python scripts/convert_document.py intro.rst -o qa/intro.md
```

- Use `--resource-path` for extra resource directories and `--embed-resources` for self-contained HTML. Recheck relative links after moving the output.
- Check whether Sphinx roles, Org custom blocks, LaTeX macros, Typst templates, and complex figures or tables survived. Inspect headings, notes, code, labels, links, and media. Record anything that needs manual mapping.
- Keep the source files. Write to a new output path by default. Use `--overwrite` when replacement is explicitly requested. [Pandoc user guide](https://pandoc.org/MANUAL.html)

Report the builds, file inspections, screenshot reviews, and static checks you actually completed.
