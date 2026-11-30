# Sphinx 文档工程

## 接手已有项目

- 从 CI、`Makefile`、`make.bat` 或项目文档找实际命令，定位源码目录和构建目标。 [sphinx-build 命令](https://www.sphinx-doc.org/en/master/man/sphinx-build.html)
- 用项目自己的环境与版本，核对依赖文件或锁文件中的 Python、Sphinx、主题、扩展及所需项目包。
- 确认配置目录，默认与源码目录相同，已有 `-c` 参数时沿用指定位置。
- 打开 `conf.py`，核对 `root_doc`、`source_suffix`、`extensions` 和静态资源路径。 [Sphinx 配置](https://www.sphinx-doc.org/en/master/usage/configuration.html)
- 改动章节时从 `root_doc` 追踪 `toctree`，把新章接到对应目录。 [Sphinx 与 rST 格式参考](../formats/sphinx-rst.md)

## 建立可构建的最小项目

以下示例使用 Python 3.13 与 Sphinx 9.2.0。各文件以 UTF-8 保存。`docs/` 放源码，构建写到源码目录以外的 `_build/`。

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
project = "文档工程手册"
language = "zh_CN"
root_doc = "index"
source_suffix = {".rst": "restructuredtext"}
extensions = []
html_static_path = ["_static"]
html_css_files = ["css/handbook.css"]
```

`docs/index.rst`

```rst
文档工程手册
============

.. toctree::
   :maxdepth: 2

   guide/start
   reference/options
```

`docs/guide/start.rst`

```rst
开始构建
========

在项目环境里检查 Sphinx 版本。

.. code-block:: text

   python -m sphinx --version

源码与输出目录的约定见 :ref:`source-and-output`。
配置说明见 :doc:`/reference/options`。
```

`docs/reference/options.rst`

```rst
构建配置
========

.. _source-and-output:

源码与输出
----------

源码位于 ``docs/``，HTML 输出位于 ``_build/html/``。
返回 :doc:`../guide/start` 查看环境检查方法。
```

`docs/_static/css/handbook.css`

```css
code.docutils.literal {
  font-variant-ligatures: none;
}
```

从 `handbook/` 运行以下命令。开发依赖安装在项目虚拟环境中，构建使用同一个解释器。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-docs.txt
.\.venv\Scripts\python.exe -m sphinx -b html -n -W docs _build/html
```

macOS 或 Linux 可按以下方式运行。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-docs.txt
.venv/bin/python -m sphinx -b html -n -W docs _build/html
```

## 扩展目录与构建配置

### 章节与交叉引用

- `docname` 以 `/` 分隔，省略扩展名，大小写与文件名一致。例如从根入口插入 `guide/start`。 [Sphinx 指令](https://www.sphinx-doc.org/en/master/usage/restructuredtext/directives.html#table-of-contents)
- 在 `guide/start.rst` 内，`../reference/options` 和 `/reference/options` 指向同一页。
- 移页或拆章后，核对 `toctree`、`:doc:` 和导航。用 `:ref:` 对应的唯一标签保留章节锚点。 [Sphinx 交叉引用](https://www.sphinx-doc.org/en/master/usage/referencing.html)

### 资源、源格式与扩展

- `html_static_path` 相对于配置目录，`html_css_files` 相对于静态目录。 [Sphinx 配置](https://www.sphinx-doc.org/en/master/usage/configuration.html)
- `image` 或 `figure` 可引用相对于当前文档的图片。`include` 片段可用未注册为源码后缀的扩展名，如 `.inc`。 [Sphinx rST 入门](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html)
- 新增 Markdown 源文件时，沿用已有解析扩展和 `source_suffix`。
- 启用扩展时，把对应包写入文档依赖，在 `conf.py` 的 `extensions` 登记模块名，再跑原构建目标。 [Sphinx 扩展](https://www.sphinx-doc.org/en/master/usage/extensions/index.html)
- 使用 `autodoc` 时，同一环境还须能导入被记录的包及文档构建所需依赖。 [Sphinx autodoc](https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html)

## 严格构建与排查

`-n` 报告未解析的引用，`-W` 让含告警的构建失败。以下 `python` 指项目文档环境中的解释器。 [sphinx-build 命令](https://www.sphinx-doc.org/en/master/man/sphinx-build.html)

多条告警并存时，从首个与配置、导入或文档树有关的诊断开始，找出共因。

- **找不到配置或根文档**。对照实际命令的源码目录、`-c` 与 `conf.py`，检查 `root_doc` 对应的源码和 `source_suffix`。
- **主题、扩展或指令加载失败**。
  - 运行 `python -m sphinx --version` 和 `python -m pip check`。
  - 核对主题、扩展和项目包的安装情况，并确认 `conf.py` 启用了正确的扩展模块。
  - 需完整异常时，运行 `python -m sphinx -b html -n -W -T docs _build/html-verify`。
- **章节或引用失联**。核对文件名、相对路径、标签与大小写。从 `root_doc` 查文档是否进入目录树，确认 `:ref:` 的标签唯一。
- **样式或图片丢失**。回查 `html_static_path`、CSS 注册和相对图片路径。在 HTML 中确认生成的引用能打开实际资源。
- **怀疑增量缓存影响结果**。运行 `python -m sphinx -b html -n -W -E -a docs _build/html-verify`，重建解析缓存，重读文档并重写输出。

## 检查产物

- 打开 `_build/html/index.html`，进入新增章节检查前后页及返回入口的导航、跨页锚点、图片与 CSS。
- 交付 PDF 时，用项目已有的 TeX 环境和 PDF 目标构建，查看 PDF 和中文字体。 [Sphinx 构建器](https://www.sphinx-doc.org/en/master/usage/builders/index.html)
  - 按示例布局，支持 `latexpdf` 的工程可运行 `python -m sphinx -M latexpdf docs _build`。
- 报告实际执行的构建目标和仍待验证的产物。
