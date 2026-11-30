# Skill Instructions and Resources

## Entry Point and Triggers

- Confirm the capability's scope and skill directory. Match the directory name to `name` in `SKILL.md`.
  Use parseable YAML frontmatter with at least `name` and `description`.
- `description` is visible during skill selection. Use natural request or task wording to describe when the skill applies, what triggers it, and what it does.
  Put core decisions and workflow in `SKILL.md`. Link to references or scripts loaded as needed and say when to use them.
- Resolve paths relative to the skill file's directory. Pass the user's project files explicitly to scripts.
  The caller provides the runtime environment.
- When revising a skill, preserve approved workflows, resource paths, and invocation policy.
  If the skill has a Codex `agents/openai.yaml`, check `policy` and keep or adjust implicit invocation as requested.

## Validate and Iterate

- Use `skill-creator` to package and validate the entry point when available.
  Check YAML, directory names, relative links, code fences, new scripts' help output, and their actual inputs and outputs.
- For changes affecting multiple paths, test one natural request that should trigger the skill and one edge case.
  To improve the skill itself, connect the new capability, run the workflow on a project under review, fix issues found in that run, and retest.
  Check discovery, instruction loading, and successful execution individually.
- Confirm that the installed copy matches the workspace source. Report the capabilities and environments that were verified and any that remain unverified.

See [OpenAI skill authoring](https://developers.openai.com/plugins/build/skills) and
[examples of skill behavior evaluation](https://developers.openai.com/blog/eval-skills).
