# 构建、截图与格式转换

## 构建与预览

1. 确认入口和目标产物，优先用项目已有的构建命令。把验证产物写到构建或临时目录，记录命令与结果。 [文档格式](document-formats.md)
2. 在 HTML 或 PDF 中核对改动处的标题、链接、图表、中文显示和行内标记。rST 或 Org 可查 HTML 元素确认强调实际生效。
3. 重排后复查目录、前后页导航与跨页引用。

## 截图

- HTML 截图用 Playwright 与 Chromium，也可选已有 Chrome 或 Edge。HTML 离线读取，所需样式、字体和图像准备为本地资源。
- PDF 截图用 PyMuPDF。使用已有父目录中的新 PNG 路径。 [截图脚本](../scripts/capture_preview.py)

命令从技能目录运行。其他工作区使用实际的脚本及输入输出路径。

```sh
uv run --no-project --with playwright python scripts/capture_preview.py site/index.html qa/index.png --full-page
uv run --no-project --with pymupdf python scripts/capture_preview.py build/book.pdf qa/page-2.png --page 2 --dpi 144
```

- 找不到 Chromium 时运行 `uv run --no-project --with playwright python -m playwright install chromium`，或指定已装的浏览器，如 `--browser-channel msedge`。
- 缺依赖时先查项目环境。临时安装出错可用 `python -m venv`，在独立环境中用 `python -m pip install` 安装所需包。
- 在同一环境运行脚本。Windows 虚拟环境的解释器在 `Scripts/python.exe`。

## Pandoc 转换

- 转换指定文件或同格式章节。先核对章序、读写格式、Markdown 方言和 Pandoc 版本。脚本输出到单文件或标准输出。 [Pandoc 转换脚本](../scripts/convert_document.py)
- 带项目模板、宏、角色、目录、编号或索引时先尝试原生构建。PDF 用原生工具或配置 Pandoc PDF 引擎。

```sh
python scripts/convert_document.py intro.org -o qa/intro.md
python scripts/convert_document.py intro.md chapter-2.md -f commonmark -t html -o qa/book.html --standalone
uv run --no-project --with pypandoc-binary python scripts/convert_document.py intro.rst -o qa/intro.md
```

- 额外资源目录用 `--resource-path`，单文件 HTML 可用 `--embed-resources`。移动产物后核对相对链接。
- 抽查 Sphinx 角色、Org 自定义块、LaTeX 宏、Typst 模板和复杂图表是否保留。检查标题、注释、代码、标签、链接与媒体，记录需要手工映射的地方。
- 保留源稿。默认新建输出，明确覆盖时用 `--overwrite`。 [Pandoc 用户手册](https://pandoc.org/MANUAL.html)

按实际操作报告构建、文件检查、截图查看和静态校验结果。
