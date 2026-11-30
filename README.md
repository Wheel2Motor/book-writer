# book-writer

[English](#english) · [简体中文](#简体中文) · [Install / 安装](#install)

## English

`book-writer` is an Agent Skill for planning, writing, and reviewing books, lessons, manuals, and structured documents. It covers Markdown and mdBook, Sphinx and reStructuredText, Emacs Org, Typst, LaTeX, and Agent Skills. It also includes Python helpers for screenshots and Pandoc conversion.

### Which version should an AI use?

| Version | Skill entry | When to use it |
| --- | --- | --- |
| `ENU` (English) | [ENU/book-writer/SKILL.md](ENU/book-writer/SKILL.md) | Your agent follows English instructions more reliably. |
| `CHS` (Simplified Chinese) | [CHS/book-writer/SKILL.md](CHS/book-writer/SKILL.md) | Your agent follows Simplified Chinese instructions reliably. |

The instruction language and the deliverable language are independent. The English skill can write a Chinese book. Ask the agent to read the selected `SKILL.md` and follow references and script paths relative to that version's `book-writer` directory.

> Use the English skill at `ENU/book-writer/SKILL.md`. Load the references needed for this task and write the deliverable in Simplified Chinese.

Use the [installation steps](#install) to make the chosen skill discoverable by Codex. Tool requirements and usage are in the [English document tools guide](ENU/book-writer/references/document-tools.md).

## 简体中文

`book-writer` 是一个用于规划、撰写和审校书稿、课程、手册与结构化文档的 Agent Skill。它支持 Markdown、mdBook、Sphinx/rST、Emacs Org、Typst、LaTeX 和 Agent Skills，也附带 Python 截图与 Pandoc 转换脚本。

### AI 应该读取哪个版本？

| 版本 | 技能入口 | 适用情况 |
| --- | --- | --- |
| `CHS`（简体中文） | [CHS/book-writer/SKILL.md](CHS/book-writer/SKILL.md) | AI 能可靠理解并执行中文指令。 |
| `ENU`（英文） | [ENU/book-writer/SKILL.md](ENU/book-writer/SKILL.md) | AI 对英文指令的理解和执行更稳定。 |

技能指令的语言与成稿语言可以单独指定。用英文技能也能写中文书。告诉 AI 读取选定版本的 `SKILL.md`，并以该版本的 `book-writer` 目录为根解析参考文件和脚本路径。

> 请读取 `ENU/book-writer/SKILL.md`，按任务需要查阅该目录下的参考文件，最终用简体中文交付。

使用中文版本时，把提示中的路径换成 `CHS/book-writer/SKILL.md`。

如果希望 Codex 自动发现技能，按下方[安装步骤](#install)操作。脚本依赖和用法见[中文文档工具指南](CHS/book-writer/references/document-tools.md)。

## Install

Choose one version per installation and copy its entire `book-writer` folder, including `SKILL.md`, `references/`, `scripts/`, and `agents/`. Keep the folder name `book-writer`. The two versions share that skill name.

每次安装选择一种语言，将对应的整个 `book-writer` 目录复制过去。保留 `SKILL.md`、`references/`、`scripts/` 和 `agents/`，目录仍命名为 `book-writer`。两个版本共用此技能名。 [Agent Skills specification / 技能规范](https://agentskills.io/specification)

| Scope / 范围 | Codex skills directory / Codex 技能目录 |
| --- | --- |
| User / 用户级 | `~/.agents/skills/` on macOS or Linux, `%USERPROFILE%\.agents\skills\` on Windows |
| Project / 项目级 | `.agents/skills/` in the destination repository / 目标仓库内的 `.agents/skills/` |

The table shows the documented Codex locations. [Codex local skill locations / Codex 本地技能目录](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

Run the commands from this repository's root for a user-level install. When updating, set `skillsDir` (PowerShell) or `skills_dir` (shell) to the directory that already contains `book-writer`, such as `$CODEX_HOME/skills` or `~/.codex/skills` on setups that use those locations.

从本仓库根目录运行下方命令可安装到用户级目录。升级已有安装时，将 `skillsDir`（PowerShell）或 `skills_dir`（Shell）设为原来的技能目录，例如当前安装所在的 `$CODEX_HOME/skills` 或 `~/.codex/skills`。

**Windows PowerShell**

```powershell
$variant = 'ENU' # Use CHS for Simplified Chinese
$skillsDir = Join-Path $env:USERPROFILE '.agents/skills'
New-Item -ItemType Directory -Path $skillsDir -Force | Out-Null
Copy-Item -LiteralPath (Join-Path $variant 'book-writer') -Destination $skillsDir -Recurse -Force
```

**macOS / Linux**

```sh
variant=ENU # Use CHS for Simplified Chinese
skills_dir="$HOME/.agents/skills"
mkdir -p "$skills_dir"
cp -R "$variant/book-writer" "$skills_dir/"
```

Then invoke `$book-writer` in Codex. For another agent, use its skill loader or point it at the selected `SKILL.md` directly. Restart Codex if the installed skill does not appear. [Codex skill invocation / Codex 技能调用](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills)

安装后可在 Codex 中调用 `$book-writer`。其他 AI 可通过自己的技能加载器安装，或直接读取选定版本的 `SKILL.md`。如果 Codex 没显示已安装的技能，可以重启后再查看。
