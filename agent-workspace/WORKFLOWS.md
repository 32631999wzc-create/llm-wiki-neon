# Agent workspace workflows

Apply the workspace [AGENTS.md](AGENTS.md) first. Use the selected vault's rules and schema for every operation.

## Intake and Wiki maintenance

1. Read the vault's Ingest workflow. Confirm whether the request covers one file, one folder or all of `Clippings/`. Identify duplicates and unresolved items using the vault's Source identity rules.
2. Preserve original material, record coverage and evidence locations, and prepare any authorized Source, Wiki and Map changes. Apply the applicable protected-content rules before writing.
3. Reopen changed files and validate dates, properties, links and original references. Update the navigation and update log where applicable. Report what was archived, reused or left pending.

Example request in Chinese

> 整理 Clippings 里指定的资料。先查重，按规则保留原件，如果证据充分就更新对应 Wiki 和知识地图。汇报实际写入的位置和待核验项。

## Query and audit

Use the vault's index, relevant Maps, titles, aliases, tags and Source evidence. Query and Lint are read-only by default. Cite concrete paths, sections or original evidence. Label uncertainty and propose scoped changes when a finding needs repair.

Example request in English

> Search the vault for related notes, answer with source links, and flag any missing evidence. Leave the vault unchanged.

## Journal entry

1. Start with text or an available transcript that the user explicitly submits as a journal entry. If the user requests a preview or indicates they are still speaking, hold the draft. If the material is missing or unusable, ask for the text or transcript. A host with transcription can provide a transcript as input.
2. Apply the vault's Record schema and writing rules. Use the date of the events, following a user-specified date first and the user's timezone when interpreting relative dates. Resolve an ambiguous date before archiving.
3. Search the canonical log path for the date. Reuse the existing log on that day, retaining its UUID, creation date and previous entries. Add the new entry to the fitting sections and keep the original wording or transcript where provided. Reuse the existing result if the same entry is submitted again. Append corrections with context when needed.
4. Write only within the authorized journal scope. Reopen the result and verify the path, actual date, fields, headings and preservation of previous entries. Return a vault-relative file path. If validation fails, report the gap and provide a preview.

Example request in Chinese

> 把下面这段话整理为昨天的日志，保留第一人称，并续写到已有的同日日志。保存后给我文件路径。
