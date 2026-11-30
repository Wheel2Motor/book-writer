# Sphinx Documentation Project

## Work with an Existing Project

- Find the actual command in CI, `Makefile`, `make.bat`, or the project documentation. Identify the source directory and build target. [sphinx-build command](https://www.sphinx-doc.org/en/master/man/sphinx-build.html)
- Use the project's environment and versions. Check its dependency or lock files for Python, Sphinx, the theme, extensions, and any required project packages.
- Identify the configuration directory. It defaults to the source directory. Keep any existing `-c` path.
- Open `conf.py` and check `root_doc`, `source_suffix`, `extensions`, and static asset paths. [Sphinx configuration](https://www.sphinx-doc.org/en/master/usage/configuration.html)
- When changing chapters, follow the `toctree` from `root_doc` and add each chapter to the appropriate tree. [Sphinx and rST syntax](../formats/sphinx-rst.md)

## Minimal Buildable Project

This example uses Python 3.13 and Sphinx 9.2.0. Save each file as UTF-8. Keep sources in `docs/` and build output in `_build/` outside the source directory. The example retains `zh_CN` and a Chinese sentence to exercise localized HTML and CJK text rendering.

```text
handbook/
├── requirements-docs.txt
└── docs/
    ├── conf.py
    ├── index.rst
    ├── guide/
    │   └── start.rst
    ├── reference/
    │   └── options.rst
    └── _static/
        └── css/
            └── handbook.css
```

`requirements-docs.txt`

```text
Sphinx==9.2.0
```

`docs/conf.py`

```python
project = "Documentation Project Handbook"
language = "zh_CN"
root_doc = "index"
source_suffix = {".rst": "restructuredtext"}
extensions = []
html_static_path = ["_static"]
html_css_files = ["css/handbook.css"]
```

`docs/index.rst`

```rst
Documentation Project Handbook
==============================

.. toctree::
   :maxdepth: 2

   guide/start
   reference/options
```

`docs/guide/start.rst`

```rst
Getting Started
===============

在项目环境里检查 Sphinx 版本。

.. code-block:: text

   python -m sphinx --version

See :ref:`source-and-output` for source and output conventions.
See :doc:`/reference/options` for configuration.
```

`docs/reference/options.rst`

```rst
Build Configuration
===================

.. _source-and-output:

Source and Output
-----------------

Source files are in ``docs/``, and HTML output is in ``_build/html/``.
Return to :doc:`../guide/start` to check the build environment.
```

`docs/_static/css/handbook.css`

```css
code.docutils.literal {
  font-variant-ligatures: none;
}
```

Run the following from `handbook/`. Install the documentation dependencies in the project virtual environment and use the same interpreter to build.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-docs.txt
.\.venv\Scripts\python.exe -m sphinx -b html -n -W docs _build/html
```

On macOS or Linux, run the following.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-docs.txt
.venv/bin/python -m sphinx -b html -n -W docs _build/html
```

## Extend Navigation and Build Configuration

### Chapters and Cross-References

- A `docname` uses `/` separators, omits the extension, and matches the file's case. Use `guide/start` from the root document, for example. [Sphinx directives](https://www.sphinx-doc.org/en/master/usage/restructuredtext/directives.html#table-of-contents)
- In `guide/start.rst`, `../reference/options` and `/reference/options` point to the same page.
- After moving or splitting pages, check `toctree`, `:doc:`, and navigation. Use unique labels with `:ref:` to keep section anchors stable. [Sphinx cross-references](https://www.sphinx-doc.org/en/master/usage/referencing.html)

### Assets, Source Formats, and Extensions

- `html_static_path` is relative to the configuration directory. `html_css_files` is relative to the static directory. [Sphinx configuration](https://www.sphinx-doc.org/en/master/usage/configuration.html)
- `image` and `figure` can link to images relative to the current document. For `include` fragments, use an extension such as `.inc` that is outside the source suffix list. [Sphinx rST primer](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html)
- When adding Markdown source files, use the project's existing parser extension and `source_suffix`.
- To enable an extension, add its package to the documentation dependencies, register the module in `extensions` in `conf.py`, and rerun the existing build target. [Sphinx extensions](https://www.sphinx-doc.org/en/master/usage/extensions/index.html)
- When using `autodoc`, the same environment must be able to import the documented package and its dependencies needed for the documentation build. [Sphinx autodoc](https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html)

## Strict Builds and Troubleshooting

`-n` reports unresolved references. `-W` fails the build on warnings. Here, `python` is the interpreter from the project's documentation environment. [sphinx-build command](https://www.sphinx-doc.org/en/master/man/sphinx-build.html)

If warnings accumulate, start with the first configuration, import, or document tree diagnostic and trace the shared cause.

- **Missing configuration or root document.** Compare the build command's source directory and `-c` with `conf.py`. Check the source file named by `root_doc` and the `source_suffix` setting.
- **Theme, extension, or directive fails to load.**
  - Run `python -m sphinx --version` and `python -m pip check`.
  - Check that the theme, extensions, and project packages are installed, and that `conf.py` enables the intended module.
  - For the full exception, run `python -m sphinx -b html -n -W -T docs _build/html-verify`.
- **Missing chapter or unresolved reference.** Check file names, relative paths, labels, and case. Follow the tree from `root_doc` and check that `:ref:` labels are unique.
- **Missing styles or images.** Check `html_static_path`, CSS registration, and relative image paths. Follow the generated HTML links to verify the assets exist.
- **Suspected incremental cache issue.** Run `python -m sphinx -b html -n -W -E -a docs _build/html-verify` to rebuild the parse cache, reread the sources, and rewrite the output.

## Check the Output

- Open `_build/html/index.html` and navigate to the new chapter. Check the previous, next, and home links, cross-page anchors, images, and CSS.
- For PDF, use the project's TeX environment and PDF target. Inspect the PDF and its Chinese fonts. [Sphinx builders](https://www.sphinx-doc.org/en/master/usage/builders/index.html)
  - With the example layout, a project that supports `latexpdf` can run `python -m sphinx -M latexpdf docs _build`.
- Report the build targets you ran and which outputs still need verification.
