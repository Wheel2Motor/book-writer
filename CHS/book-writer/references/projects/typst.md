# Typst 多文件书稿项目

- 从项目说明、构建脚本或 CI 确定 `typst compile` 的入口和项目根。
- 沿 `#include` 查章序，沿 `#import` 查模板和依赖。沿用现有命名、页式、标题层级和交付目录。

## 最小项目

下面的书稿用入口安排章序，用本地模板统一版式。将各段代码保存到标出的文件中。示例使用已由 Typst 发现的 `Noto Serif SC`，也可换成环境中可用的中文字体。

```text
main.typ
template.typ
chapters/
  01-observe.typ
  02-compare.typ
assets/
  scale.svg
```

**`main.typ`**

```typst
#import "template.typ": book
#show: book.with("观察与记录")

#include "chapters/01-observe.typ"
#include "chapters/02-compare.typ"
```

**`template.typ`**

```typst
#let book(title, body) = {
  set document(title: title)
  set page(paper: "a5", numbering: "1")
  set text(font: "Noto Serif SC", lang: "zh", size: 11pt)
  set heading(numbering: "1.1")

  align(center, text(size: 20pt, weight: "bold", title))
  outline(title: [目录])
  pagebreak()
  body
}
```

**`chapters/01-observe.typ`**

```typst
= 记录读数 <record>

先记录读数和单位。用示意图说明读数时，应让读者认出标记的位置。

#figure(
  image("/assets/scale.svg", width: 55%),
  caption: [圆点标出本次读数的位置。],
) <scale>
```

**`chapters/02-compare.typ`**

```typst
= 比较两次读数

沿用 @record 的记录方式。以 @scale 为例，圆点从中间刻度移到右侧刻度，表示读数增加了一格。
```

**`assets/scale.svg`**

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 32">
  <path d="M10 16h100 M10 9v14 M60 9v14 M110 9v14" fill="none" stroke="#263238" stroke-width="2"/>
  <circle cx="60" cy="16" r="6" fill="#0b7285"/>
</svg>
```

## 模板与路径

- `#import "template.typ": book` 导入 `book` 函数。`#show: book.with(...)` 将模板应用到后续内容。 [制作模板](https://typst.app/docs/tutorial/making-a-template/)
- `#include` 在当前位置插入目标文件求值后的正文。章节需要调用其他模块的函数时，在该章显式导入。 [模块](https://typst.app/docs/reference/scripting/#modules)
- 相对路径以写下该路径的文件为起点。例如 `01-observe.typ` 可引用 `../assets/scale.svg`。
- 路径以 `/` 开头时从项目根查找，在包内从包根查找。 [路径与项目根](https://typst.app/docs/reference/foundations/path/)
- 命令行默认以入口所在目录为项目根。入口和资源须位于设定的项目根内。入口在 `src/main.typ`、资源在项目根的 `assets/` 时，从项目根运行以下命令。

  `typst compile --root . src/main.typ build/book.pdf`

## 构建

在项目根运行以下命令。已有 `build` 目录时，直接运行编译命令并选择本次输出文件。

```sh
typst --version
typst fonts --variants
mkdir build
typst compile --root . main.typ build/book.pdf
```

## 字体和包

### 中文字体

- 字体用 `typst fonts --variants` 返回的家族名。`lang: "zh"` 指定语言，字形由可用字体提供。 [Typst 字体配置](https://typst.app/docs/reference/text/text/#parameters-font)
- 项目自带可分发字体时，以 `typst fonts --font-path fonts --variants` 检查，并在编译命令加 `--font-path fonts`。
- 抽看汉字、全角标点、粗体和必要的中英文混排。记录实际构建的 Typst 版本与字体来源。

### 本地模板和外部包

- 本例按文件路径引用本地模板，无需 `typst.toml`。
- 导入外部包时，用 `@preview/包名:版本` 保留确切名称和版本，并核对包支持的 Typst 版本。 [包导入](https://typst.app/docs/reference/scripting/#packages)
- 将功能或模板作为包导入或分发时，在 `typst.toml` 的 `[package]` 声明名称、版本和入口。支持用包创建项目时，再配置 `[template]`。 [包清单](https://github.com/typst/packages/blob/main/docs/manifest.md)

## 验收

- 打开 PDF 核对目录章序、跨章引用、图像和字体。
- 移动章节或资源后，重跑入口命令，检查编译警告和受影响页面。
- 需要预览图片时，截取实际 PDF 页。 [文档工具](../document-tools.md)
