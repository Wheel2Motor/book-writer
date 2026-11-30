# Document Project Setup and Build

| Project markers | Guide |
| --- | --- |
| `.typ` entry point, templates, and chapters | [Typst project](projects/typst.md) |
| `conf.py`, root `.rst` file, or MyST pages | [Sphinx project](projects/sphinx.md) |
| `book.toml` and `SUMMARY.md` | [mdBook project](projects/mdbook.md) |
| Plain Markdown manuscript or single-file export | [Markdown manuscript](projects/markdown.md) |
| `publish.el`, Org publishing definitions, or a main `.org` file | [Org project](projects/org.md) |
| Main `.tex` file, chapters, a TeX engine, and `.bib` | [LaTeX project](projects/latex.md) |
| `SKILL.md` and optional resource directories | [Agent Skills project](projects/agent-skill.md) |

## From Source to Output

1. **Find the actual entry point.** Use the file tree, project docs, dependency declarations, build scripts, or CI to identify the root, tool versions, source list, and output directory.
   - `.md` identifies the source format. Follow an existing site's builder and settings, or convert an individual file to the requested format. [Document tools](document-tools.md)
2. **Connect the source files.** Start a new project with a buildable skeleton. Place sources, styles, static assets, and output in their designated directories. Follow existing naming conventions.
   - Add each new chapter to the contents, chapter list, or main file. Check that its resources can be found.
3. **Build and verify.** Run the native build from the project root. Check the hierarchy, representative text, internal links, images, and Chinese fonts.
   - Trace the first build error to the configuration, dependencies, paths, or source syntax. If you cannot run every step, record what you checked and which steps remain.
