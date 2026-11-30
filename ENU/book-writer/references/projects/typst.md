# Multi-File Typst Manuscript

- Find the `typst compile` entry point and project root in the project documentation, build scripts, or CI.
- Follow `#include` for chapter order and `#import` for templates and dependencies. Keep the existing naming, page layout, heading levels, and output directory.

## Minimal Project

The entry file orders the chapters, and a local template sets the layout. Save each block to the named file. The example uses `Noto Serif SC`, or you can select an available Chinese font that Typst detects. The first chapter retains a Chinese sentence to verify CJK typesetting.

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
#show: book.with("Observation and Recording")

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
  outline(title: [Contents])
  pagebreak()
  body
}
```

**`chapters/01-observe.typ`**

```typst
= Record the Reading <record>

先记录读数和单位。 When a diagram shows the reading, make its marker easy to identify.

#figure(
  image("/assets/scale.svg", width: 55%),
  caption: [The dot marks the current reading.],
) <scale>
```

**`chapters/02-compare.typ`**

```typst
= Compare Two Readings

Follow the method in @record for both readings. In @scale the dot moves from the middle tick to the right tick when the reading increases by one division.
```

**`assets/scale.svg`**

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 32">
  <path d="M10 16h100 M10 9v14 M60 9v14 M110 9v14" fill="none" stroke="#263238" stroke-width="2"/>
  <circle cx="60" cy="16" r="6" fill="#0b7285"/>
</svg>
```

## Templates and Paths

- `#import "template.typ": book` imports the `book` function. `#show: book.with(...)` applies the template to the content that follows. [Making a template](https://typst.app/docs/tutorial/making-a-template/)
- `#include` inserts the evaluated content of the target file. If a chapter calls functions from another module, import them in that chapter. [Modules](https://typst.app/docs/reference/scripting/#modules)
- Resolve relative paths from the file that contains them. For example, `01-observe.typ` can use `../assets/scale.svg`.
- Paths starting with `/` resolve from the project root or, inside a package, from the package root. [Paths and the project root](https://typst.app/docs/reference/foundations/path/)
- The CLI defaults to the directory containing the entry file as the project root. The entry file and assets must be inside the selected root. If the entry is `src/main.typ` and resources are in root-level `assets/`, run the following from the root.

  `typst compile --root . src/main.typ build/book.pdf`

## Build

Run the following from the project root. If `build` already exists, run the compile command and choose the output file.

```sh
typst --version
typst fonts --variants
mkdir build
typst compile --root . main.typ build/book.pdf
```

## Fonts and Packages

### Chinese Fonts

- Use a family name listed by `typst fonts --variants`. `lang: "zh"` specifies the language. Available fonts provide the glyphs. [Typst font settings](https://typst.app/docs/reference/text/text/#parameters-font)
- If the project bundles redistributable fonts, list them with `typst fonts --font-path fonts --variants` and pass `--font-path fonts` to the compiler.
- Spot-check Chinese characters, full-width punctuation, bold text, and mixed Chinese and English text as applicable. Record the Typst version and the source of the fonts used.

### Local Templates and External Packages

- This example references the local template by file path and needs no `typst.toml`.
- When importing an external package, keep its exact name and version in the form `@preview/package-name:version`. Check which Typst version it supports. [Package imports](https://typst.app/docs/reference/scripting/#packages)
- To import or distribute functions or templates as a package, declare the name, version, and entry point in `[package]` in `typst.toml`. Add `[template]` if the package can create a project. [Package manifest](https://github.com/typst/packages/blob/main/docs/manifest.md)

## Verify the Output

- Open the PDF and check chapter order in the table of contents, cross-chapter references, images, and fonts.
- After moving chapters or assets, rerun the entry command and check the compiler warnings and affected pages.
- If a preview image is needed, capture the actual PDF page. [Document tools](../document-tools.md)
