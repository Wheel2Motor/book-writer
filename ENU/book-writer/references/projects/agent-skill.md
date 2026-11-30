# Set Up an Agent Skills Project

## Directory and Entry Point

- Define the skill's scope around the requests that should trigger it. A minimal skill contains only `SKILL.md`.
- Add documentation, scripts, and templates as needed. Explain in the entry point when to use each resource. [Agent Skills specification](https://agentskills.io/specification)
- Put Codex-specific settings in `agents/openai.yaml`. [Codex skills documentation](https://developers.openai.com/codex/skills)

```text
release-notes/
├── SKILL.md
└── references/
    └── inputs.md
```

The `name` in `SKILL.md` matches the directory name. You can record the version as a string in `metadata`.

```markdown
---
name: release-notes
description: Use when the user asks to draft or review release notes based on the change records for a specified version.
metadata:
  version: "1.0.0"
---

# Release Notes

Use the [input requirements](references/inputs.md) to locate the version and change records. Write release notes for confirmed changes that affect users. Flag any behavior that needs a source.
```

Use `references/inputs.md` to state what material is needed.

```markdown
# Input Requirements

Confirm the release version and scope using the material provided by the user. Trace each impact on behavior to a change record or a confirmed design note.
```

## Validate and Install

1. Validate the YAML front matter, directory name, and relative Markdown paths. If `skill-creator` is available, run the following command with an interpreter that has PyYAML. Replace the example paths.

   `python path/to/skill-creator/scripts/quick_validate.py ./release-notes`

   When helper scripts need project data, accept paths as arguments. Check the output for both valid and failing inputs.
2. Confirm the skill directory the target environment uses. For project sharing, use `.agents/skills/`. For user-level installation, use the directory the environment recognizes for that user.
   - Copy the complete skill directory and preserve the relative locations of `references/` and optional `scripts/`.
3. Try a natural request to verify discovery and execution. Test an out-of-scope or narrowly scoped request to check routing.
   - After upgrading, verify the installed version and check that all resources are present. [Evaluating skill behavior](https://developers.openai.com/blog/eval-skills)
