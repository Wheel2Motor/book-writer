# mdBook 项目

有 `book.toml` 和源目录中的 `SUMMARY.md`，或已有 `mdbook build` 入口时，按 mdBook 项目处理。

单独的 Markdown 文稿按目标方言编写。mdBook 项目还需维护章序、导航、预处理器和产物。

## 配置

- 检查 `book.toml`、构建命令和 mdBook 版本，沿用现有主题与插件。 [mdBook 命令行](https://rust-lang.github.io/mdBook/cli/index.html)
- `book.toml` 配置书名与语言。`book.src` 默认是 `src`，`build.build-dir` 默认是 `book`。相对路径以书的根目录为准。
- 构建默认创建缺失章节。设为 `build.create-missing = false` 后，缺页会报错。 [通用配置](https://rust-lang.github.io/mdBook/format/configuration/general.html)
  - 构建已有项目之前先核对此设置。

## 目录、链接与资源

- 在源目录大写的 `SUMMARY.md` 维护章名、顺序和路径。用统一的 `-` 列表写编号章，以缩进表示子层级。
- 分部用一级标题。前言和附录可用独立链接放在编号章之前或之后。
- `- [章名]()` 显示为不可点击的草稿章。正文完成后填入路径，交付前检查范围内是否还有草稿。 [目录语法](https://rust-lang.github.io/mdBook/format/summary.html)
- 链接和图片相对于当前源文件。跨章用相对 `.md` 路径，HTML 构建时会改成页面链接。改标题后核对锚点，必要时用显式 ID 保留旧地址。 [Markdown 链接与标题](https://rust-lang.github.io/mdBook/format/markdown.html)
- 随站点发布的附件放在源目录下，如 `src/assets/`。移动章节后检查 `SUMMARY.md`、入链、出链与资源路径。 [构建产物](https://rust-lang.github.io/mdBook/cli/build.html)

## 最小可运行示例

在同一目录下创建以下文件。也可先用命令初始化，再替换配置和目录并添加章节与附件。 [初始化命令](https://rust-lang.github.io/mdBook/cli/init.html)

`mdbook init example-book --title "计算入门" --ignore none`

### `book.toml`

```toml
[book]
title = "计算入门"
language = "zh-CN"
src = "src"

[build]
build-dir = "book"
create-missing = false
```

### `src/SUMMARY.md`

```markdown
# Summary

[前言](preface.md)

# 基础篇

- [准备](guide/start.md)
    - [核对结果](guide/check.md)
- [进阶练习]()
```

### `src/preface.md`

```markdown
# 前言

从[准备](guide/start.md)开始，完成一次加法核对。
```

### `src/guide/start.md`

```markdown
# 准备

打开[示例输入](../assets/input.txt)，然后查看[预期结果](check.md#result)。
```

### `src/guide/check.md`

````markdown
# 核对结果

## 预期结果 { #result }

将两个输入数相加，应得到 4。

```rust
assert_eq!(2 + 2, 4);
```
````

### `src/assets/input.txt`

```text
2
2
```

## 构建与验收

1. 从 `book.toml` 所在目录运行 `mdbook build`。需要独立输出目录时，用 `mdbook build --dest-dir <输出目录>`。 [构建命令](https://rust-lang.github.io/mdBook/cli/build.html)
   - 检查 `book/index.html`、`book/guide/check.html` 和 `book/assets/input.txt`。
2. 打开受影响页面，检查目录层级、草稿状态、前后章导航、链接和资源。
   - 需要交互预览时，用 `mdbook serve --hostname 127.0.0.1 --port 3000`，完成后停止服务。 [预览命令](https://rust-lang.github.io/mdBook/cli/serve.html)
3. 有 Rust 示例时，用 `mdbook test` 运行文档测试。其他语言在对应环境验证。代码围栏标明语言，纯文本可标 `text`。 [代码测试](https://rust-lang.github.io/mdBook/cli/test.html)

## 常见问题

- **缺页或顺序错误**。核对 `book.src`、`SUMMARY.md` 的大小写、文件路径和列表缩进。
- **链接失效**。检查生成后的 `.html` 路径、锚点和文件名大小写。
- **预览或 CI 缺少预处理器**。核对版本、安装路径与配置，让编辑和构建使用一致的环境。
