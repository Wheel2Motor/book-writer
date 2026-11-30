---
name: book-writer
description: Plan, write, continue, and review books, long-form writing, textbooks, lessons, and handouts. Set up and build Typst, Sphinx/reStructuredText, mdBook, Emacs Org, LaTeX, and Agent Skills (SKILL.md) projects. Edit Markdown and other source formats. When the content structure is open and the user has not delegated it, offer options and wait. Deliver complete prose with examples and diagrams, check contradictions, omissions, and formatting, and verify technical claims online and in a matching local source environment when feasible. Includes Python screenshot and Pandoc conversion tools.
metadata:
  version: "1.7.0"
---

# Write books, teaching materials, and structured documents

## Choose a workflow

Confirm the deliverable and read only the references the task calls for. For tasks with several parts, use the relevant workflows together.

| Task | Reference |
| --- | --- |
| Plan a new book, lesson, course, or document tree | [Structure options](references/structure-patterns.md) |
| Write, continue, or revise for a particular genre | [Genre guides](references/genre-selection.md) |
| Review or finalize a manuscript | [Editorial review](references/editorial-review.md) |
| Verify technical facts, version-specific behavior, or runnable examples | [Source and runtime verification](references/technical-verification.md) |
| Coordinate multiple chapters, draft in batches, or reorder a manuscript | [Long manuscripts](references/long-manuscripts.md) |
| Set up, configure, or repair a project | [Project setup](references/project-setup.md) |
| Write skill instructions, fix markup, or check Chinese and Latin typesetting | [Document formats](references/document-formats.md) |
| Build, take Python screenshots, or convert with Pandoc | [Document tools](references/document-tools.md) |

## Plan the structure

- **When to ask first.** For a new book, group of chapters, course, standalone lesson, new document tree, or major reorganization, offer two to four options in the first reply if the structure is open and the user has not delegated it. Give short sample outlines or lesson sequences, explain the tradeoffs, and recommend one.
- **Wait for the choice.** Ask for any needed audience, topic, or lesson length in the same reply. Wait for the user's choice before drafting a detailed outline or body text. Prepare independent material in the meantime.
- **When to proceed.** Follow an established structure. When the user delegates the choice, make it and explain it briefly. Proceed directly with targeted additions, edits, review, technical scaffolding, configuration, build fixes, or conversion.
- **After the choice.** Define each chapter's purpose, prerequisites, and links to adjacent chapters. Check coverage and overlap. Record the choice for long projects. When reordering an existing draft, map its paragraphs before checking transitions, numbering, and references.

## Write the draft

- **Complete the requested scope.** Write the explanations, steps, or scenes in the agreed order. Fill gaps in reasoning and cause and effect. Check adjacent chapters and established details. Deliver an outline when that is the requested deliverable. Track headings and plans as outline progress.
- **Include a relevant example in each unit.** This also applies to overviews and introductory chapters. For explanatory writing, give a situation and an outcome. Use scenes for fiction and source-supported passages for nonfiction about real events.
- **Break up dense prose and illustrate complex ideas.** Give each paragraph one main idea or change. Use numbered steps for multi-step processes and tables for side-by-side comparisons. Diagrams can clarify branches, timelines, or structures. Explain what the reader should notice. Use a simple text diagram when delivering plain text.
- **Explain useful historical context.** When verifiable history explains a counterintuitive term or practice, add a short paragraph near its first appearance. Cover the original problem, how the practice came about, and what it means today. Describe disputed origins in line with the available evidence.
- **Use precise language.** Default to natural, professional prose. Replace vague phrases such as “a gotcha” with the specific condition, error, or limitation. Use consistent terminology and formatting. Preserve intentional character voices, spoken scripts, and quotations.

## Verify, review, and deliver

- Check original sources and the conditions under which claims hold. Label hypothetical or fictional examples. When chapters conflict, compare versions, dates, points of view, and established details. Locate both statements and flag unresolved issues.
- Search online for primary sources supporting important technical claims. When the source and tools are available, reuse or set up a matching environment and run a small test. Follow any source limits set by the user. [Technical verification](references/technical-verification.md)
- Check that the draft, examples, and attachments meet the outline's commitments. In targeted edits, preserve the author's meaning and established facts. Flag issues outside the requested scope. Ask before changing an agreed audience, main storyline, or conclusion.
- For review-only work, give the location, evidence, and proposed fix. Make authorized edits and check their effects. Report progress on full manuscripts and batches by the body text and examples actually written.
- Validate or render in the target format. Disclose assumptions, unfinished work, unverified results, and open questions. Mark drafts with gaps that affect understanding or use as provisional or pending verification.
