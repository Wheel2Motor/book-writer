# 配置 Org 项目

- **单册书稿**可由 `book.org` 汇集 `chapters/`，再调用项目的 Org 导出后端。
  - 章节可用 `#+INCLUDE: "chapters/intro.org" :minlevel 1` 嵌入。 [Org 文件包含](https://orgmode.org/manual/Include-Files.html)
- **多页面 HTML** 可用 `ox-publish`，分别配置 Org 文档和静态资源。 [Org 发布配置](https://orgmode.org/manual/Configuration.html)

## 多页面最小例子

```text
org-handbook/
├── publish.el
└── content/
    ├── index.org
    ├── guide.org
    └── assets/
        └── site.css
```

`publish.el` 从自身位置解析项目目录，将产物和发布缓存写入 `build/`。

```elisp
;;; publish.el --- Build the handbook -*- lexical-binding: t; -*-

(require 'ox-html)
(require 'ox-publish)

(let* ((root (file-name-directory load-file-name))
       (source (expand-file-name "content/" root))
       (output (expand-file-name "build/html/" root)))
  (setq org-publish-timestamp-directory (expand-file-name "build/.org-cache/" root)
        org-export-use-babel nil
        org-publish-project-alist
        `(("pages"
           :base-directory ,source
           :base-extension "org"
           :publishing-directory ,output
           :recursive t
           :publishing-function org-html-publish-to-html)
          ("assets"
           :base-directory ,(expand-file-name "assets/" source)
           :base-extension "css\\|png\\|svg"
           :publishing-directory ,(expand-file-name "assets/" output)
           :recursive t
           :publishing-function org-publish-attachment)
          ("handbook" :components ("pages" "assets")))))

(defun handbook-publish ()
  (org-publish "handbook" t))
```

`content/index.org` 引用同级页面和样式。

```org
#+TITLE: 使用手册
#+HTML_HEAD: <link rel="stylesheet" href="assets/site.css" />

阅读 [[file:guide.org][操作指南]]，了解如何核对版本。
```

`content/guide.org` 提供一个实际页面。

```org
#+TITLE: 操作指南

* 核对版本

请运行 ~tool --version~ 查看当前版本。
```

`content/assets/site.css` 提供最小样式。

```css
body { max-width: 52rem; margin: 2rem auto; }
```

## 发布与检查

从项目根目录运行 `emacs -Q --batch -l publish.el -f handbook-publish`。 [Org 触发发布](https://orgmode.org/manual/Triggering-Publication.html)

- 查看 `build/html/index.html`、`guide.html` 和 `assets/site.css`。跨页链接应指向发布后的 `.html`。
- 页面移到子目录后，按产物位置重新核对静态资源的相对地址。
- 完整发布时用 `org-publish` 的强制参数，尤其是共用 `INCLUDE` 或 `SETUPFILE` 有变动时。 [Org 发布动作](https://orgmode.org/manual/Publishing-action.html)
- 示例只导出内容。按实际项目需求配置 Babel 执行。

## 单册 PDF

- 查看 LaTeX 导出设置，核对 `org-latex-classes`、编译引擎和字体。 [Org LaTeX 导出](https://orgmode.org/guide/LaTeX-Export.html)
- 必要时检查导出的 `.tex` 和构建日志。 [LaTeX 项目](latex.md)
