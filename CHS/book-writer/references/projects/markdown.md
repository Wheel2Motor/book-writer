# 组织普通 Markdown 书稿

## 识别构建入口

- 有 `book.toml` 和 `SUMMARY.md` 时，按 mdBook 项目维护。 [mdBook](mdbook.md)
- Sphinx 使用 MyST 时，沿用项目的入口和依赖。 [Sphinx](sphinx.md)
- 只有 Markdown 稿件时，选定目标方言，分开存放章节、资源和产物。按明确的章序交给构建器或转换器。 [Markdown 语法参考](../formats/markdown.md)

## 两章书稿转 HTML

下面以 CommonMark 为例。`01-intro.md` 写正文入口，`02-example.md` 写下一章。实际章序以构建命令中的输入顺序为准。

```markdown
# 开始记录

清楚写下观察到的现象，再记录发生的时间。
```

```markdown
# 核对记录

例如，写下“上午 10 点，门厅的温度计显示 22 °C”，读者就能区分观察时间、地点和读数。
```

从两个文件所在目录运行下面的命令。将脚本路径换成实际的技能目录。无系统 Pandoc 时可使用指南中的临时依赖命令。

```sh
mkdir build
python path/to/book-writer/scripts/convert_document.py 01-intro.md 02-example.md -f commonmark -o build/book.html --standalone
```

## 检查导出结果

- 打开 `build/book.html`，查看章序、标题层级和正文。
- 检查分章页面的相对链接和合订书的内部锚点。移动 `build/` 后，重新核对链接与资源路径。
- 需要将图片嵌入单文件 HTML 时，可选用 `--embed-resources`。 [文档工具](../document-tools.md)
