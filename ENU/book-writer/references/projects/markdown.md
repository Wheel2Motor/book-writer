# Organize a Plain Markdown Manuscript

## Identify the Build Entry Point

- Use the mdBook workflow when `book.toml` and `SUMMARY.md` are present. [mdBook](mdbook.md)
- When Sphinx uses MyST, follow the project's existing entry point and dependencies. [Sphinx](sphinx.md)
- For a plain Markdown manuscript, choose the target dialect and put chapters, resources, and output in separate locations. Pass the chapters to the builder or converter in the intended order. [Markdown syntax reference](../formats/markdown.md)

## Convert Two Chapters to HTML

This example uses CommonMark. Put the first chapter in `01-intro.md` and the second in `02-example.md`. The input order in the build command sets the chapter order.

```markdown
# Start a Record

Describe what you observed, then record when it happened.
```

```markdown
# Check the Record

For example, “At 10 a.m., the lobby thermometer read 22 °C” tells the reader when and where the reading was taken and what it was.
```

Run these commands from the directory containing both chapters. Substitute the actual skill directory in the script path. If Pandoc is unavailable on the system, use the guide's temporary dependency command.

```sh
mkdir build
python path/to/book-writer/scripts/convert_document.py 01-intro.md 02-example.md -f commonmark -o build/book.html --standalone
```

## Check the Export

- Open `build/book.html` and check chapter order, heading levels, and body text.
- Verify relative links between separate chapter pages and internal anchors in the combined book. Recheck links and resources after moving `build/`.
- To embed images in a single HTML file, use `--embed-resources`. [Document tools](../document-tools.md)
