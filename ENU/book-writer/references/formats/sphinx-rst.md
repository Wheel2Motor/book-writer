# Sphinx Projects and reStructuredText

## Work from the Project Entry Point

- Read the build command, dependencies, and `conf.py` to identify the source directory, `root_doc`, theme, extensions, source types, and builder.
  Follow existing paths, heading levels, and domain roles. For a new project, set `project` and `root_doc` and create the corresponding entry document.
  Use `language = "zh_CN"` where appropriate for a Chinese project. [Sphinx quick start](https://www.sphinx-doc.org/en/master/usage/quickstart.html)
- In `toctree`, entries are usually document names relative to the current document, with extensions omitted.
  Indent options and content, with a blank line between them. After reordering, check reachability from the entry document. [Sphinx directives](https://www.sphinx-doc.org/en/master/usage/restructuredtext/directives.html)
- `:doc:` links to a document, `:ref:` targets a unique project-wide label, and domain roles such as `:py:func:` link to registered objects.
  Put a label such as `.. _label-name:` above the target section heading with a blank line between them. [Sphinx cross-references](https://www.sphinx-doc.org/en/master/usage/referencing.html)
- Use heading adornments long enough for the text and consistent at each level.
  Leave a blank line between `.. code-block:: language` and its indented body. [Sphinx rST primer](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html)

This Chinese `index.rst` links to `install.rst` and its version-check section.

```rst
安装指南
========

.. toctree::
   :maxdepth: 2

   install

参见 :doc:`install` 和 :ref:`核对版本 <install-check>`。
```

Define the target in `install.rst`.

```rst
安装
====

.. _install-check:

核对版本
--------

.. code-block:: text

   python --version
```

## Inline Markup and Chinese Boundaries

- rST uses `*强调*` for emphasis and `**加粗**` for strong emphasis. Inline literals use paired double backticks.
  Keep delimiters flush with their contents. By default, Docutils requires a text-block boundary, whitespace, or accepted punctuation outside the markers.
  With Han characters touching both sides, `请先**检查**版本。` may display as written. [Docutils inline markup recognition](https://docutils.sourceforge.io/docs/ref/rst/restructuredtext.html#inline-markup-recognition-rules)
- An ordinary space outside the markers provides a boundary and remains visible in the output.
  For tight setting, use a backslash followed by a space. Docutils removes the escaped space from the output.
  Use project prose spacing and preserve characters in commands, code, and literal examples.
  If `character_level_inline_markup` is enabled, verify asterisks, backticks, and pipes that should display literally.
  [Docutils character-level inline markup](https://docutils.sourceforge.io/docs/ref/rst/restructuredtext.html#character-level-inline-markup)

These examples show ordinary spaces, tight emphasis, and a tight cross-reference in Chinese.

```rst
请先 **检查** 版本。可用 ``tool --version`` 核对。

请先\ **检查**\ 版本。

请先\ :ref:`核对版本 <install-check>`\ 再继续。
```

## Validate with the Project Build

- Use the project's environment and target. With `docs` as the source directory, run `sphinx-build -b html -n -W docs _build/html`.
  Check build status and missing-reference warnings. Use the corresponding target for PDF or another deliverable format. [sphinx-build command](https://www.sphinx-doc.org/en/master/man/sphinx-build.html)
- Open the output and check navigation, cross-references, code rendering, and markup boundaries in Chinese.
  If dependencies are missing, record the targets that still need verification.
