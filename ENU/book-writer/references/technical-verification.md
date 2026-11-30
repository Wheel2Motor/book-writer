# Verify technical content and test locally

- List claims that affect understanding, decisions, or reproducibility. Examples include mechanisms, research findings, standards, APIs, commands, defaults, compatibility, and performance.
- When the user limits sources or prohibits browsing, work from the permitted materials and identify what still needs checking.

## Check primary sources online

1. Identify the target version from a lockfile, configuration, version command, or commit history. For current standards, recent releases, or research findings, search to confirm the relevant date or version.
2. Search using public project names, versions, commands, standard identifiers, or details about a paper. Use official documentation for the target version, specifications, release notes, source code or tests at the relevant tag, original papers, and public data. Read the original material to check the specific claim.
3. Record the link, section or clause, and version or commit. Note the date where it matters. When sources disagree, compare their versions, configurations, platforms, and study conditions. Explain the discrepancy and where each claim applies.

## Set up an environment and run focused checks

1. Test key examples, implementation details, or discrepancies between documentation and behavior when feasible. Use the existing project first. For another version, use an official tag, commit, or source archive and set up an isolated environment with the project's commands and dependency constraints.
2. Check the configuration, entry point, implementation, and existing tests. Run the example, build, or test with minimal input and inspect its output, exit status, and logs. If using a released build, record its version and environment. Test performance claims under the relevant benchmark conditions.
3. Record what was tested, the version, platform or key dependencies, commands, inputs, expected result, and actual result. Limit conclusions to what the test covered. If hardware, data, or dependencies are unavailable, list the sources checked and the results still to verify.

**Worked verification example.** On Windows, use mdBook 0.5.3. Add a reference to a missing chapter in `SUMMARY.md` and run `mdbook build`.

- With `build.create-missing = false`, the build returned a nonzero exit status and did not create the chapter file.
- With the setting changed to `true`, the build succeeded and created the chapter. [mdBook 0.5.3 configuration reference](https://raw.githubusercontent.com/rust-lang/mdBook/v0.5.3/guide/src/format/configuration/general.md)
