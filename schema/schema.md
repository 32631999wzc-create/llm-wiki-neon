# Global schema

[Vocabulary](vocabulary.yaml) defines valid enums, display labels and directory mappings. Type modules add fields and required sections. See [Relations](relations.md) for evidence and protection and [Writing](writing.md) for language, headings and layout.

## Classification and paths

Classify by the page's main purpose. Every business note has one `type` and one of its allowed `subtype` values. Create separate linked pages when distinct purposes need independent maintenance.

| Type | Purpose | Path |
| --- | --- | --- |
| [Wiki](types/wiki.md) | Reusable knowledge and topic navigation | `01-Wiki/<subtype-dir>/YYYY-MM/<name>.md` for knowledge notes. Maps go directly under `01-Wiki/Maps/`. |
| [Source](types/source.md) | Publication context, original and traceable evidence | `02-Sources/<subtype-dir>/YYYY-MM-DD/<title>.md`, using `processed_at`. |
| [Record](types/record.md) | Personal events, reflections and ideas in their original context | `03-Records/Logs/YYYY-MM/YYYY-MM-DD Log.md`, using the date recorded. |
| [Project](types/project.md) | Plans, milestones, results and decisions | `04-Projects/YYYY-MM-DD/<title>.md`, using `created`. |
| [Asset](types/asset.md) | A reusable deliverable that can be run, filled in, or applied | `05-Assets/<subtype-dir>/YYYY-MM-DD/<title>.md`, using `created`. |

- **Date and identity.** Use `YYYY-MM-DD` for dates and `YYYY-MM` for monthly folders. Preserve `id` when moving or renaming. Update affected references in the same change. Sources without an approved archive date can stay in intake.
- **Names and attachments.** Directory names follow the English vocabulary. Titles and filenames may use the language of the note. Clarify ambiguous names. Store non-Markdown attachments near the page or in the owning type directory's `_Attachments/`. Preserve Source originals in their [dedicated archive](types/source.md#originals-archive).
- **System pages.** The root `README.md`, `AGENTS.md`, `home.md`, `index.md`, `schema/` and `01-Wiki/update-log.md` are repository or navigation entries. They have no business-note Frontmatter. A note elsewhere with the same name follows its type's rules.

## Frontmatter

- **Fields.** Use lowercase English `snake_case` for keys and enums. Preserve plugin-owned properties and use each YAML key once. Write required and applicable conditionally required fields explicitly. Omit empty optional strings and unused optional keys. Use `null` only where allowed and `[]` where an empty list is valid.
- **Lists.** Use YAML sequences. Remove duplicate references after resolving targets. A property containing an Obsidian link is a quoted string.
- **Dates.** Each date describes its own event. Use the vault's local calendar date for a new event.

| Required | Type | Rule |
| --- | --- | --- |
| `id` | String | Unique UUID. Keep it for the life of the note. |
| `type` | Enum | Use a type in [Vocabulary](vocabulary.yaml). |
| `subtype` | Enum | Must belong to its type. |
| `status` | Enum | Must belong to the primary type, subject to subtype rules. |
| `created` | Date | Original creation date. |
| `updated` | Date | Date of the last actual content or metadata change. It cannot precede `created`. |

| Optional or conditional | Type | Rule |
| --- | --- | --- |
| `aliases` | List of strings | Alternate names, abbreviations or translated terms. Values must be nonblank and unique after trimming. An empty list is allowed. |
| `tags` | List of strings | Topic labels supported by the page. Use Obsidian tag syntax without a leading hash or whitespace. Deduplicate case-insensitively. Slash groups are available for secondary tags. |
| `source_refs` | List of Wiki-links | Page-level evidence. Targets must be existing Source, Record or Project notes, excluding the current note. Cite exact locations in the body. An empty list is allowed. |
| `superseded_by` | Wiki-link | Formal successor. See [Relations](relations.md#formal-supersession). |
| `format` | Enum | Use only for Source or Asset when the original medium or delivered format is known. See below. |

## Media format

Use the medium of the original Source or delivered Asset. A transcript, OCR extract or Markdown overview retains the original medium. Video with an audio track is `video`. An article with illustrative images can be `text`. Use `mixed` when each medium carries indispensable content. Use one value from [Vocabulary](vocabulary.yaml).

## Wiki update log

Record actual Wiki content, tag and navigation changes in `01-Wiki/update-log.md`. Latest dates first. Each entry has a date, affected note links, a change summary and verification results.

- **Number headings.** The first entry's H2 can be `## 1 YYYY-MM-DD · Topic`. When one date has multiple changes, assign stable daily numbers in registration order and put the highest first. Add `Entry 01` to the originally unnumbered entry when adding the second. Keep numbered heading prefixes consecutive in display order.
- **Preserve history.** Insert backfilled entries at the actual change date. Correct earlier entries through a new entry that refers to the original. Keep existing text and links.

## Body and internal links

Use YAML Frontmatter and exactly one natural H1 for each business note. Apply [heading numbering and supported labels](writing.md). Add `To verify` or `待核验` for missing evidence, and leave irrelevant optional sections out. Required substantive content still needs evidence before acceptance.

Obsidian links use vault-relative paths with forward slashes. Use the Markdown note path without its extension, as in `[[01-Wiki/Maps/园艺]]`, or add a display label after a pipe. Keep extensions for non-Markdown attachments. Quote links in YAML. Link only to existing targets. For cross-language labels, preserve the exact target path and use aliases or display labels for alternate terms. Obsidian generates backlinks.
