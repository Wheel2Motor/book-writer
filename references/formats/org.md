# Org 文档与书稿

## 写标题、链接与抽屉

- 标题用行首的 `* `、`** ` 等分级，正文段落用空行分开。
  沿用 `#+TITLE:`、导出选项、包含文件和标题属性。 [Org 语法](https://orgmode.org/worg/org-syntax.html)
- 链接写作 `[[目标][文字]]`。稳定内链如 `[[#install][安装小节]]`，
  对应标题的属性抽屉中设置唯一 `CUSTOM_ID`。 [Org 内部链接](https://orgmode.org/manual/Internal-Links.html)
- 属性抽屉紧跟标题或计划时间行。普通抽屉用 `:名称:` 与 `:END:` 围住元数据或笔记，
  按交付要求检查抽屉是否导出。
  [Org 抽屉](https://orgmode.org/manual/Drawers.html) [Org 导出设置](https://orgmode.org/manual/Export-Settings.html)

```org
#+TITLE: 使用手册
#+OPTIONS: d:nil

* 安装
:PROPERTIES:
:CUSTOM_ID: install
:END:

安装后运行 ~tool --version~ 查看版本。

* 快速检查

参见 [[#install][安装小节]]。
```

## 强调、字面量与中文边界

- Org 用 `*加粗*`、`/斜体/`、`_下划线_`、`=字面文本=`、`~代码~`。
  标记内侧紧贴内容，外侧字符由 `org-emphasis-regexp-components` 判定。
  Org 9.8.7 默认导出时，`请先*检查*版本。` 和 `请先 *检查*，再继续。` 都保留星号。
  可用 `请先 *检查* 版本。`，以普通空格分隔标记外侧，通过改写避开全角标点前插空格。
  [Org 强调与等宽文本](https://orgmode.org/manual/Emphasis-and-Monospace.html) [Org 解析语法](https://orgmode.org/worg/org-syntax.html)
- `=...=`、`~...~` 按字面处理内容，例如 `请保留 =**原文**= 的星号。`。
  用零宽空格消除歧义时，核对 Org 版本的识别行为及产物是否保留该字符。
  供复制的命令、标识符和引文保持原字符。 [Org 转义](https://orgmode.org/manual/Escape-Character.html)
- 多行字面示例用 `#+BEGIN_EXAMPLE` 与 `#+END_EXAMPLE`。
  源码用带语言名的 `#+BEGIN_SRC` 与 `#+END_SRC`。
  原内容以 `*`、`,*`、`#+` 或 `,#+` 起行时按字面块规则加逗号，再检查导出或提取。
  [Org 字面示例](https://orgmode.org/manual/Literal-Examples.html)

```org
#+BEGIN_EXAMPLE
,* 这一行展示字面星号。
,#+TITLE: 这是示例内容
#+END_EXAMPLE

#+BEGIN_SRC python :exports code
print("你好")
#+END_SRC
```

## 用目标导出器验收

- 沿用项目的 Emacs、Org 版本和导出后端。用 `C-c C-e` 选格式，或运行项目的批处理。
  可用 `M-x org-lint` 辅助检查源稿。
- 仅验证源文稿语法时，可运行以下命令导出 HTML，关闭 Babel 及其头参数处理。
  `emacs -Q --batch 手册.org --eval "(progn (require 'ox-html) (let ((org-export-use-babel nil)) (org-html-export-to-html)))"`
- 检查产物的目录层级、中文强调、锚点、抽屉可见性和源码内容。
  HTML 有代码高亮要求时检查 `htmlize.el` 或其他高亮方案。
  PDF 检查 LaTeX/PDF 工具链和中文排版。
  [Org 导出](https://orgmode.org/manual/Exporting.html) [Org 代码导出](https://orgmode.org/manual/Exporting-Code-Blocks.html)
