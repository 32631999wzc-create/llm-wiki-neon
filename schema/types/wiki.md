# Wiki

Use `type: wiki`. See [global fields](../schema.md), [Vocabulary](../vocabulary.yaml) and [Relations](../relations.md) for protection and evidence.

## Subtypes

- **Entity.** An identifiable object such as a tool, organization or product. Explain what it is, how to recognize it, what it does and which versions matter.
- **Concept.** A mechanism, principle or framework that applies across cases. Explain what it is, how it works and where it applies.
- **Method.** A reusable procedure with prerequisites, steps and result checks. Put executable scripts, prompts and fillable templates in [Assets](asset.md).
- **Map.** A topic's reading structure and navigation. A knowledge note with related links still follows its actual subject.

Classify a mixed explanation or procedure by the reader's main task. Choose Concept for understanding a mechanism or Method for performing a procedure.

## Wiki note names

- **Monthly archive.** Place Methods, Concepts and Entities in their subtype's `YYYY-MM/` folder. Use `YYYY-MM-DD PrimaryTag - Title.md` for one note on a date, or `YYYY-MM-DD-NN PrimaryTag - Title.md` for multiple notes. Keep a natural H1.
- **Preparation date.** Use the date of creation or of a substantive revision to conclusions, scope, steps, examples or key evidence. Preserve the date when changes only affect layout, links, tags, relations or directory structure. Preserve `created` and update `updated` according to the global rules.
- **Shared daily sequence.** Methods, Concepts and Entities share one sequence per date. Start at `01`, assign new notes after the highest number, and retrofit `01` on the original unnumbered note when adding the second, subject to permission and protection. Same-day revisions retain their number. Preserve historical gaps.
- **References.** Keep the UUID and natural title when renaming. Change affected file and heading links together. Check protection before modifying file paths or references.
- **Maps.** Put `<topic>.md` directly in `01-Wiki/Maps/`, without a date prefix.

## Primary tags

Give each Method, Concept and Entity one `primary_tag` that represents the main knowledge task. Check nearby notes and reuse the canonical wording for equivalent topics. Use secondary tags for tools, narrower techniques and lifecycle stages. Prefer the term the intended readers use, including Chinese.

Use a single valid tag segment that is safe in a filename, such as `园艺` or `interaction-design`. The value must match the filename component and first entry of `tags`, and appear there once. Use the same spelling on Maps. On a tag-only change, preserve the preparation date, sequence and UUID, and update all affected paths and references. Preserve human corrections and apply [protection](../relations.md#content-protection).

## Fields and review state

| Field | Type | Requirement |
| --- | --- | --- |
| `primary_tag` | String | Required for Entity, Concept and Method. Follow the rules above. |
| `reviewed` | Boolean | Optional, defaults to `false`. Only a human review sets it to `true`. |
| `parent_map` | Wiki-link or null | Required for Maps. A root Map uses `null`. Any other Map links to one valid parent Map. |
| `review_after` | Date | Optional planned review date. Reaching the date does not change status automatically. |

`verified` requires `reviewed: true` and complete core knowledge. A note with `reviewed: true` can be `verified` or `needs_review`. An unreviewed note can also use `needs_review`.

## Map hierarchy and navigation

A Map has one parent at most, defined by `parent_map`. Disallow self-links and cycles. Keep hierarchy and references consistent when moving, integrating or superseding Maps. Update the root Map list in `index.md`.

### Primary-tag navigation

Under **Knowledge Structure**, give each primary tag a matching topic heading. Link the canonical notes there and identify their types. Group narrower topics by reading task or knowledge branch if needed. Add **Related Sources** (`相关来源`) within the same topic for archived Sources that support it, using the note's `source_refs` where available. Deduplicate by topic. Keep claim-level evidence in the knowledge notes.

Maintain affected groups, order and references when adding, renaming, retagging or merging notes. Apply [heading numbering](../writing.md#heading-numbering).

## Required sections

| Subtype | English headings in order | Chinese equivalents |
| --- | --- | --- |
| Entity | Identity and Definition, Core Information, Related Knowledge, Evidence and Sources | 定义与识别、核心信息、关联知识、依据与来源 |
| Concept | Definition, Core Principles, Scope, Related Knowledge, Evidence and Sources | 定义、核心原理、适用范围、关联知识、依据与来源 |
| Method | Purpose and Goals, Prerequisites and Scope, Procedure, Verification and Limits, Related Knowledge, Evidence and Sources | 目标与用途、前提与适用条件、执行方法、验证与限制、关联知识、依据与来源 |
| Map | Topic Scope, Knowledge Structure, Key Entry Points, Related Maps | 主题范围、知识结构、关键入口、相关地图 |

Use optional sections for versions, applications, variations, cautions or pending verification where relevant. Describe wholly original thinking as original and distinguish it from claims supported by external evidence. For a Map with no related Maps, write `None` or `无`. Keep navigation targets valid.

## Standalone reading check

Open with what the reader can understand, do or decide. Combine sources around the reader's task. Integrate overlapping knowledge and include conditions, cases and exceptions. Explain conflicting accounts by their evidence, context and versions. Give exact evidence locations near important claims. Distinguish reported results, original exercises and inferences.

| Subtype | What the note contains | What a reader can do using only the note |
| --- | --- | --- |
| Method | Goal, applicability, inputs, ordered steps, intermediate outputs, decision criteria, an end-to-end example and at least one plausible failure with a response | Prepare the inputs, execute the example, judge success, and respond to a failure |
| Concept | Plain-language definition, mechanism or relationships, a concrete example, scope and common misunderstandings | Explain the mechanism and decide whether it applies to a new case |
| Entity | Identity, aliases, purpose, key characteristics, scenarios, constraints and relevant versions | Recognize the entity, choose when to use it, and find the evidence for key facts |

Put specialist pages at the relevant point in a complete main method. Give a specialist page its own entry when it serves an independent input, outcome or maintenance need. Keep the main procedure usable from start to finish. If a gap prevents standalone use, document the missing evidence and the next check. An eligible Source can be archived while its Wiki remains pending.

## Maintenance triggers

Use new evidence or usage feedback to improve existing pages first. Recheck conclusions, neighboring notes and Maps. When a note is too thin, stale or contradicted, record the specific gap and the validation needed. Propose protected changes for review. After full integration, follow [cleanup rules](../relations.md#cleanup-after-full-integration).
