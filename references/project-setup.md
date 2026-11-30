# 文档项目配置与构建

| 项目线索 | 需要时查看 |
| --- | --- |
| `.typ` 入口、模板和章节文件 | [Typst 项目](projects/typst.md) |
| `conf.py`、入口 `.rst` 或 MyST 页面 | [Sphinx 项目](projects/sphinx.md) |
| `book.toml` 与 `SUMMARY.md` | [mdBook 项目](projects/mdbook.md) |
| 普通 Markdown 多文件书稿或单文件导出 | [Markdown 书稿](projects/markdown.md) |
| `publish.el`、Org 发布定义或单册 `.org` 入口 | [Org 项目](projects/org.md) |
| `.tex` 主文件、章节、TeX 引擎和 `.bib` | [LaTeX 项目](projects/latex.md) |
| `SKILL.md` 与可选资源目录 | [Agent Skills 项目](projects/agent-skill.md) |

## 从入口到产物

1. **找到实际入口。** 从文件清单、项目说明、依赖声明、构建脚本或 CI 确定根目录、工具版本、正文清单和产物目录。
   - `.md` 表明源格式。已有站点按实际构建器和配置操作，单文件可按交付要求转换。 [文档工具](document-tools.md)
2. **接通源文件。** 新项目先搭可构建的骨架。源文件、样式、静态资源与产物各放在约定目录，沿用已有命名。
   - 新增章节时，把源文件连到目录、章节清单或主文件，并确认依赖资源可查。
3. **构建并验收。** 从项目根执行原生命令，检查目录层级、代表性正文、内链、图片及中文字体。
   - 从首个构建错误追查配置、依赖、路径或源文语法。受限时记录已检查的内容和未运行的步骤。
