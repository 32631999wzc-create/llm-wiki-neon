# Evidence, relationships and protection

## Evidence

- **Distinguish origins.** Label original text and media, automatic speech recognition (ASR), optical character recognition (OCR), visual description, human testimony and agent synthesis. Keep source claims and later inferences distinguishable.
- **Cite precise locations.** Supply a page, section, time range, speaker turn or original file location. Quote verbatim only against the preserved original. Mark transcription and OCR verification status. Paraphrase visual descriptions and synthesized interpretations.
- **Track uncertainty.** Preserve sources and review status for disputed, unverified or potentially stale claims. Report conflicts with the context that could explain them.

## Knowledge relationships and merging

1. In body links, state relationships such as contains, depends on, contrasts with, applies to or derives from. Sharing a topic or source alone establishes no hierarchy.
2. Keep one canonical Wiki note per knowledge object. Put alternate names in `aliases`, and disambiguate distinct meanings. Link related notes that serve different purposes.
3. Add compatible knowledge and new evidence to the existing Wiki. Preserve the former claim and correction basis for substantive corrections. Where claims conflict, retain known positions with sources and validation status. Remove source references only after verifying they are invalid.

### Cleanup after full integration

Compare the destination against the old page's unique conclusions, procedures, examples, limitations and evidence. Check that readers can use it independently. Keep genuinely independent pages.

After an authorized merge, remap useful links in notes, properties, indexes, maps, templates and automations. Verify links before removing the fully integrated page and redundant entries. Use one maintained destination. Retain or dispose of old copies according to explicitly authorized retention scope. A complete merge needs no redirect or supersession stub.

## Formal supersession

- **Eligible types.** Wiki, Project and Asset may link to a formal successor through `superseded_by`. The successor must exist and assume the same primary role. Normally it has the same `type` and `subtype`. Maps must be succeeded by valid Maps.
- **Classification changes.** Prefer correcting the original classification and path while retaining its UUID. A cross-subtype successor within the same type requires human approval.
- **Chain integrity.** Disallow self-links, cycles and missing targets. Preserve historical pages and valid incoming references. Use body links for ordinary relationships.

## Content protection

- **Reviewed Wiki notes.** `reviewed: true` protects the body, path, classification, tags, aliases, evidence links, knowledge relations, Map structure and supersession. Propose a diff for human approval. Within authorized write scope, the one automatic review-state change is `verified` to `needs_review` with the actual `updated` date.
- **Other Wiki notes.** Preserve identifiable human-authored text. Agent-generated content can be revised within the authorized scope.
- **Other types.** Preserve Record wording and chronology and Source originals, initial transcripts and evidence positions. Corrections retain the original value and basis. Append changes to established Project decisions. Preserve the history and successor references of deprecated Assets.
