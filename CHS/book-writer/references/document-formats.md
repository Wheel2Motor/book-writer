# 文档格式与中英文排版

先读实际入口、相邻源文件和构建命令。
按扩展名选读参考，再对照项目的解析器、扩展、版本和样式。

| 源文件或项目 | 按需读取 |
| --- | --- |
| `SKILL.md`、技能目录或 `agents/openai.yaml` | [技能说明与资源](formats/skill.md) |
| `.rst`、Sphinx `conf.py` 或 Sphinx 文档树 | [Sphinx 与 reStructuredText](formats/sphinx-rst.md) |
| `.org` 或 Org 导出 | [Emacs Org](formats/org.md) |
| `.md`、Markdown 书稿或文档网站 | [Markdown](formats/markdown.md) |
| `.typ` 或 Typst 书稿 | [Typst](formats/typst.md) |
| `.tex` 或 LaTeX 多文件书稿 | [LaTeX](formats/latex.md) |

- Sphinx 使用 MyST 等 Markdown 解析器时，按项目的 Markdown 方言写页面。
- mdBook 的源目录按 `book.toml` 和章节清单确认。
- 搭建工程、组织章节、补配置或修复构建时，读[文档项目配置](project-setup.md)。

## 区分文字间距与语法边界

- 新写或修改的中文正文中，汉字与相邻英文词语、数字之间默认留一个半角空格。
  例如 `使用 Python 3 编译`、`在第 2 章阅读 Org 文档`。
  中文标点通常紧贴正文。已有体例时，间距、数值、单位和术语按项目处理。
- rST 和 Org 的行内标记内侧紧贴文字，外侧遇到汉字时用半角空格最稳妥。
  例如 `请将 *配置文件* 放在项目根目录。`。
  行首、行末、标点和转义边界按各格式参考检查。
- 按段落或表格说明单元格调整正文间距，避免对整份源稿批量替换。
  命令、代码块与行内代码、链接目标、路径、文件名、数学源码、属性、标签、
  YAML 值、表格数据和逐字引文以保留原值为先。
- Markdown、Typst 和 LaTeX 各有标记、转义和排版规则。
  改动相邻字符后，核对渲染中的文字、强调范围和链接目标。
  在最终产物检查中文字体、字号和样式。

需要跨格式转换或截图时，读[构建、截图与格式转换](document-tools.md)。
