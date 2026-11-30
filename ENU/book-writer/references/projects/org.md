# Set Up an Org Project

- For a **single manuscript**, gather `chapters/` in `book.org` and use the project's Org export backend.
  - To include a chapter, use a directive such as `#+INCLUDE: "chapters/intro.org" :minlevel 1`. [Including Org files](https://orgmode.org/manual/Include-Files.html)
- For **multipage HTML**, use `ox-publish` and configure Org pages and static assets separately. [Org publishing configuration](https://orgmode.org/manual/Configuration.html)

## Minimal Multipage Example

```text
org-handbook/
├── publish.el
└── content/
    ├── index.org
    ├── guide.org
    └── assets/
        └── site.css
```

`publish.el` locates the project relative to its own file and writes the output and publishing cache under `build/`.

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

`content/index.org` links to a sibling page and a stylesheet.

```org
#+TITLE: Handbook
#+HTML_HEAD: <link rel="stylesheet" href="assets/site.css" />

Read the [[file:guide.org][User Guide]] to learn how to check the version.
```

`content/guide.org` contains the linked page.

```org
#+TITLE: User Guide

* Check the Version

Run ~tool --version~ to check the installed version.
```

`content/assets/site.css` provides a minimal stylesheet.

```css
body { max-width: 52rem; margin: 2rem auto; }
```

## Publish and Inspect

Run `emacs -Q --batch -l publish.el -f handbook-publish` from the project root. [Triggering Org publication](https://orgmode.org/manual/Triggering-Publication.html)

- Inspect `build/html/index.html`, `guide.html`, and `assets/site.css`. Cross-page links should point to the published `.html` files.
- When a page moves to a subdirectory, recheck its relative asset paths in the output.
- Use the force argument to `org-publish` for a full rebuild, especially after a shared `INCLUDE` or `SETUPFILE` changes. [Org publishing actions](https://orgmode.org/manual/Publishing-action.html)
- This example exports content only. Configure Babel execution according to the project's needs.

## Single-Volume PDF

- Check the LaTeX export settings, including `org-latex-classes`, the compiler, and the fonts. [Org LaTeX export](https://orgmode.org/guide/LaTeX-Export.html)
- Inspect the exported `.tex` and build log if needed. [LaTeX project](latex.md)
