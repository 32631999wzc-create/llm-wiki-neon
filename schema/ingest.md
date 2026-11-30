# Ingest workflow

Follow [AGENTS.md](../AGENTS.md) for permission and completion. Use [global schema](schema.md), the relevant type modules and [writing rules](writing.md). Archive-only, summary-only and preview requests set the limits for that run.

## Default workflow

1. **Identify and preserve.** Read the actual material, record its coverage, and check for an existing Source by [identity](types/source.md#source-identity). Decide whether it is new, duplicate, an addition to an existing source, or pending verification. Preserve the original and provenance. Use `processed_at` for the Source and original paths once archive checks pass.
2. **Synthesize knowledge.** Apply the workflow below. Check existing notes, use the best evidence, and respect [Relations](relations.md). A usable Source can be archived while knowledge synthesis remains pending.
3. **Maintain navigation.** Update affected primary-tag groups and Source links in existing Maps. Create a new Map when a navigational purpose and authorization exist. Update `index.md` for root-map changes.
4. **Archive and verify.** Resolve references, verify frontmatter and body headings, and check the original and attachments. Apply [attachment naming](types/source.md#image-attachment-names) where relevant. Remove the verified item from intake, log any actual Wiki changes, and report skipped or pending items.

## Wiki synthesis

1. **Define a reading task.** Decide what a reader should be able to explain, perform or judge. Search titles, aliases and Maps. Update a suitable existing note. For multiple sources on the same task, integrate them into the main method and link only independently useful specialist notes at the relevant step.
2. **Gather usable evidence.** Read the actual available material, transcript and relevant images or tables. Extract claims, steps, cases, limitations and precise evidence locations. Record material gaps.
3. **Resolve and organize.** Combine overlapping material and retain complementary details. Explain differences in terms of evidence, version and context. Flag unresolved conflicts. Open with the outcome, then explain the mechanism or the full sequence.
4. **Make it usable.** Give concrete steps, intermediate results and checks for a Method. Give examples and boundaries for an Entity or Concept. Trace key claims to evidence. Label fictional exercises and inferences.
5. **Check names and tags.** Apply the [Wiki rules](types/wiki.md#wiki-note-names). Synchronize primary tag, filename and navigation links.
6. **Read independently and verify.** Walk through the task with only the Wiki note. Fill gaps or report them. Verify written files, evidence links, protection and navigation. Record completed Wiki updates.

## Intake and originals

- **Inventory.** `Clippings/` holds material awaiting processing, including attachments and authorized assets. For a whole-inbox request, inspect its subfolders recursively and confirm attachment ownership.
- **Archive after validation.** Move verified Source originals under the [originals archive](types/source.md#originals-archive). Preserve original wording, provenance, and attachments. Archive other inputs with the corresponding note or use verified provenance links. Leave unresolved entries in intake.
- **Duplicates.** When a duplicate publication and its accessible archived original are verified, reuse the existing Source and remove the duplicate intake and its exclusive attachments under the authorized scope. Preserve shared attachments. Do not archive a second copy of the same confirmed intake.

## Asset intake

Check existing Assets and `Clippings/Asset-Intake/` for the same deliverable, version and use case. Use one temporary Markdown entry per item with accessible provenance, version, and the complete content or delivery link as applicable. Follow [asset permissions](../AGENTS.md#4-changes-and-verification) where the artifact is a repository or multi-file package. Defer intake if provenance cannot be checked.

Compare both Skill and Prompt entries before archive. Follow [single-file archive rules](types/asset.md#single-file-skill-and-prompt-archives) for eligible items. Verify completeness and links, then clear the corresponding intake entry. Reuse verified existing versions.
