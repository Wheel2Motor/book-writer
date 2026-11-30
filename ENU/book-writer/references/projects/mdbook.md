# mdBook Project

Use the mdBook workflow when `book.toml` is at the project root and `SUMMARY.md` is in the source directory, or when the project already uses `mdbook build`.

Write standalone Markdown in the target dialect. An mdBook project also needs chapter order, navigation, preprocessors, and build output maintained.

## Configuration

- Check `book.toml`, the build command, and the mdBook version. Keep the project's existing theme and plugins. [mdBook command line](https://rust-lang.github.io/mdBook/cli/index.html)
- `book.toml` sets the title and language. `book.src` defaults to `src`, and `build.build-dir` defaults to `book`. Configuration paths are relative to the book root.
- A build creates missing chapter files by default. Set `build.create-missing = false` to fail when a chapter is missing. [General configuration](https://rust-lang.github.io/mdBook/format/configuration/general.html)
  - Check this setting before building an existing project.

## Contents, Links, and Assets

- Keep chapter names, order, and paths in the source directory's uppercase `SUMMARY.md`. Use a consistent `-` list for numbered chapters and indent subchapters.
- Use level-one headings for parts. Add front matter and appendices as standalone links before or after the numbered chapters.
- `- [Chapter title]()` creates a draft entry that readers cannot click. Add the path once the text is ready, and check for any remaining drafts in scope before delivery. [Summary syntax](https://rust-lang.github.io/mdBook/format/summary.html)
- Resolve links and images relative to the current source file. Use relative `.md` paths for cross-chapter links. The HTML build converts them to page links. After changing a heading, check its anchor and set an explicit ID if the old URL needs to keep working. [Markdown links and headings](https://rust-lang.github.io/mdBook/format/markdown.html)
- Put attachments that ship with the site under the source directory, such as `src/assets/`. After moving a chapter, review `SUMMARY.md`, incoming and outgoing links, and asset paths. [Build output](https://rust-lang.github.io/mdBook/cli/build.html)

## Minimal Working Example

Create the following files in one project. You can also initialize the project first, then replace its configuration and contents and add the chapters and attachment. The example keeps a Chinese phrase and the `zh-CN` locale to check CJK output. [Initialization command](https://rust-lang.github.io/mdBook/cli/init.html)

`mdbook init example-book --title "Introduction to Arithmetic" --ignore none`

### `book.toml`

```toml
[book]
title = "Introduction to Arithmetic"
language = "zh-CN"
src = "src"

[build]
build-dir = "book"
create-missing = false
```

### `src/SUMMARY.md`

```markdown
# Summary

[Preface](preface.md)

# Fundamentals

- [Prepare](guide/start.md)
    - [Check the Result](guide/check.md)
- [Advanced Exercises]()
```

### `src/preface.md`

```markdown
# Preface

Start with [Prepare](guide/start.md) and check a simple addition.
```

### `src/guide/start.md`

```markdown
# Prepare

Open the [sample input](../assets/input.txt), then check the [expected result](check.md#result).
```

### `src/guide/check.md`

````markdown
# Check the Result

## Expected Result { #result }

Add the two input numbers. The expected result (预期结果) is 4.

```rust
assert_eq!(2 + 2, 4);
```
````

### `src/assets/input.txt`

```text
2
2
```

## Build and Verify

1. Run `mdbook build` from the directory containing `book.toml`. To build into a separate directory, use `mdbook build --dest-dir <output-directory>`. [Build command](https://rust-lang.github.io/mdBook/cli/build.html)
   - Check `book/index.html`, `book/guide/check.html`, and `book/assets/input.txt`.
2. Open the affected pages and check the contents hierarchy, draft entries, previous and next chapter links, and assets.
   - For interactive preview, run `mdbook serve --hostname 127.0.0.1 --port 3000` and stop the server when finished. [Preview command](https://rust-lang.github.io/mdBook/cli/serve.html)
3. For Rust examples, run `mdbook test` to execute documentation tests. Verify examples in other languages in their own environments. Label each code fence with its language, or use `text` for plain text. [Code tests](https://rust-lang.github.io/mdBook/cli/test.html)

## Troubleshooting

- **Missing page or wrong order.** Check `book.src`, the case of `SUMMARY.md`, file paths, and list indentation.
- **Broken links.** Check generated `.html` paths, anchors, and file name casing.
- **Preprocessor missing in preview or CI.** Check versions, installation paths, and configuration so editing and building use consistent environments.
