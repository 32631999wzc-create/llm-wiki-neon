# LLM Wiki Neon

An Obsidian vault template for building a durable, evidence-linked wiki with an LLM agent. Keep source material, compile useful knowledge from it, and update the same wiki as new evidence arrives.

The starter is plain Markdown and YAML. You need a file-capable agent for automated maintenance. Obsidian provides the reading and navigation interface. No community plugin or separate service is required.

## Quick start

1. On GitHub, choose **Use this template → Create a new repository**. Choose a private repository if you plan to add private notes. Downloading the ZIP and extracting it also works.
2. In Obsidian, open the extracted or cloned repository folder as a vault. Open [Home](home.md) for the workflow and [Index](index.md) for the navigation entry points.
3. Open that same folder in your agent. Tell it to read [AGENTS.md](AGENTS.md) first. Place a UTF-8 Markdown note or supported file in `Clippings/`.
4. Ask the agent to run Ingest on that item. Review the preserved original, Source note, Wiki change, map links and update log. Then ask a question and run a read-only lint.

## Repository layout

```text
AGENTS.md             Agent entry point and write boundaries
schema/               File layout, frontmatter and workflow rules
Clippings/            Intake for new material
01-Wiki/              Concepts, Entities, Methods, Maps, and update log
02-Sources/           Text-Image and Audio-Video Source notes, plus _Originals
03-Records/           Personal logs
04-Projects/          Project plans
05-Assets/            Skills, Prompts, Templates, Scripts, and Deliverables
home.md               Vault workflow
index.md              Vault navigation
```

The archive starts empty. Ingest preserves a source original and produces a Source note with identity, coverage and evidence locations. Wiki notes organize reusable knowledge by topic. They can draw on multiple sources and remain readable on their own. Maps group knowledge and Source links by primary tag.

| Operation | What the agent does |
| --- | --- |
| **Ingest** | Verify the input, reuse existing sources where appropriate, preserve originals, synthesize Wiki notes, and maintain navigation. |
| **Query** | Search maps, titles, aliases, tags and notes. Answer with vault-relative evidence and flag gaps. |
| **Lint** | Inspect structure, links, duplicates and evidence. Report findings with locations. Fixes require authorization. |

## Chinese-language vaults

Keep the English folder names, YAML keys and enum values. Write notes, filenames, tags, map headings and queries in Simplified Chinese, Traditional Chinese, English, or a mix. Use the source language for quotes and evidence. Set common Chinese and English equivalents as aliases where they help readers find the same note. Choose one canonical spelling for each primary tag.

The [writing rules](schema/writing.md#language-and-heading-labels) define English and Chinese section labels. The [source rules](schema/types/source.md#chinese-language-sources) cover Douyin, Xiaohongshu, Bilibili, WeChat, WeChat Official Accounts and Zhihu. UTF-8 and vault-relative links keep paths portable across languages and operating systems.

## First run with a fictional clipping

Create `Clippings/窗台育苗观察.md` with the text below. These are fictional observations for testing the workflow.

```markdown
# 窗台育苗观察

虚构演练。播种后第 7 天，靠窗的一盘有 8 株出苗，离窗较远的一盘有 5 株出苗。两盘的温度、浇水量和种子批次没有记录，因此不能判断差异由光照引起。
```

1. **Ingest.** Ask the agent to read `AGENTS.md`, ingest that clipping, authorize a Wiki note and a map for the primary tag `园艺`, then report the paths and evidence limits.
2. **Inspect.** Expect the original in `02-Sources/_Originals/YYYY-MM-DD/`, a Source under `02-Sources/Text-Image/YYYY-MM-DD/`, and a Wiki note under its type's monthly directory. The date is the actual ingest date. The Wiki should link to the Source, the map should link to both, `index.md` should list the new root map, and the update log should record the change. The local clipping can use a SHA-256 of the original as its Source identity.
3. **Query.** Ask “这条记录能证明光照提高了出苗率吗？” A good answer cites the note and original and explains that the observation cannot establish causation.
4. **Lint.** Ask in either language for a read-only check of the new entries. Verify the Source paths and dates, Wiki tag and filename, numbered sections, map links, evidence claim and update log. The Lint request should leave the vault unchanged.

## Reference and license

Neon adapts [Andrej Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) into a reusable Obsidian vault with explicit schema, evidence and review rules.

Released under the [MIT License](LICENSE).
