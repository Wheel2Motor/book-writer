# Typst 书稿

## 入口与语法

- 找到主 `.typ`、模板入口、章节包含关系、资源目录和依赖版本。
  沿用 `#set` 与 `#show` 规则。章序由主文件、模板或项目脚本决定。
- 正文 `*重要*` 表示加粗，`_强调_` 表示强调，`= 标题` 是一级标题。
  `#` 从正文进入代码，代码中的 `[...]` 可包含正文。
  按模式转义字面字符，如正文 `\#`。数学模式中的变量与字面文字按语义写。
- 标号贴在目标元素上，正文用 `@标签` 引用。启用目标层级编号后检查引用和目录。
  示例用 `Noto Serif SC` 排中文，可换成项目已有的中文字体。

```typst
#set text(lang: "zh", font: ("Libertinus Serif", "Noto Serif SC"))
#set heading(numbering: "1.1")

= 安装与验证 <install>
启动 Python 3 并运行 *版本检查* 命令。

参见 @install 中的操作说明。
```

## 构建与检查

- `#include "chapters/intro.typ"` 等相对路径以所处源文件为基准。
  资源须在构建的项目根内。子目录入口需访问上级资源时，按项目配置指定根目录，
  或用 `typst compile --root . src/main.typ build/book.pdf`。
- 从项目根用 `typst compile main.typ build/book.pdf` 或已有命令生成 PDF。
  输出目录沿用项目配置。查错误和字体告警，核对目录、标题编号、引用、代码示例和公式。
- 用 `typst fonts --variants` 核对中文字体和可用样式。
  抽看粗体、斜体是否可辨，尤其是发生字体回退的段落。

官方参考 [Typst 语法](https://typst.app/docs/reference/syntax/)、
[路径与项目根](https://typst.app/docs/reference/foundations/path/)、
[字体配置](https://typst.app/docs/reference/text/text/#parameters-font)。
