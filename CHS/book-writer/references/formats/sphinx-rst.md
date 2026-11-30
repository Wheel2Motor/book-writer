# Sphinx 项目与 reStructuredText

## 按工程入口写作

- 先读构建命令、依赖和 `conf.py`，确认源码目录、`root_doc`、主题、扩展、源文件类型和构建器。
  新章沿用现有路径、标题层级和域角色。新项目可设 `project`、`root_doc` 并创建对应入口。
  中文项目可按需设 `language = "zh_CN"`。 [Sphinx 快速入门](https://www.sphinx-doc.org/en/master/usage/quickstart.html)
- `toctree` 条目通常是相对当前文档的文档名，省略扩展名。
  选项与内容缩进，中间留空行。重排后从入口检查可达性。
  [Sphinx 指令](https://www.sphinx-doc.org/en/master/usage/restructuredtext/directives.html)
- `:doc:` 指向文档，`:ref:` 指向全项目唯一标签，`:py:func:` 等域角色指向已登记的对象。
  `.. _标签名:` 放在目标节标题前，用空行隔开。 [Sphinx 交叉引用](https://www.sphinx-doc.org/en/master/usage/referencing.html)
- rST 标题用足够长且同层一致的符号线。`.. code-block:: 语言` 与缩进块体之间留空行。
  [Sphinx rST 入门](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html)

入口 `index.rst` 可以这样引用 `install.rst`。

```rst
安装指南
========

.. toctree::
   :maxdepth: 2

   install

参见 :doc:`install` 和 :ref:`核对版本 <install-check>`。
```

`install.rst` 中相应的目标可以这样定义。

```rst
安装
====

.. _install-check:

核对版本
--------

.. code-block:: text

   python --version
```

## 行内标记与中文边界

- rST 用 `*强调*`、`**加粗**`，行内字面量用成对的双反引号。标记内侧紧贴内容。
  Docutils 默认要求外侧是文本块边界、空白或允许的标点。
  汉字直接紧贴两侧时，`请先**检查**版本。` 可能原样显示。
  [Docutils 行内标记识别规则](https://docutils.sourceforge.io/docs/ref/rst/restructuredtext.html#inline-markup-recognition-rules)
- 外侧的普通空格既划分解析边界，也在产物中留空。需要紧排时，用反斜杠加空格，
  Docutils 会消去这处转义空格。正文间距按项目约定，命令、代码和字面示例保留原字符。
  若启用 `character_level_inline_markup`，检查需要原样显示的星号、反引号和竖线。
  [Docutils 字符级行内标记](https://docutils.sourceforge.io/docs/ref/rst/restructuredtext.html#character-level-inline-markup)

```rst
请先 **检查** 版本。可用 ``tool --version`` 核对。

请先\ **检查**\ 版本。

请先\ :ref:`核对版本 <install-check>`\ 再继续。
```

## 用工程实际构建验收

- 使用项目环境和目标。`docs` 是源码目录时，可用 `sphinx-build -b html -n -W docs _build/html`。
  检查构建状态与缺失引用告警。PDF 或其他交付格式用对应目标。
  [sphinx-build 命令](https://www.sphinx-doc.org/en/master/man/sphinx-build.html)
- 打开产物核对导航、交叉引用、代码渲染与中文标记边界。缺少依赖时记录待验证的目标。
