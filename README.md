# LLM Wiki Neon

A durable, evidence-linked wiki template for **Obsidian**, **Codex**, and other LLM agents with local file access.

The wiki uses plain Markdown and YAML. You can browse and navigate it in Obsidian without community plugins or a separate service. The project rules guide your agent as it organizes material, connects related notes, and maintains the wiki over time. Each round of work builds on a growing body of reusable knowledge.

## Core capabilities

- **Ingest and build knowledge.** Import new material and preserve the originals. Create Source notes with references to specific evidence, synthesize reusable knowledge into Concept, Entity, and Method notes, organize those notes in knowledge maps, and keep the index and update log current.
- **Query with evidence.** Search maps, tags, and notes to build an answer. Cite the evidence and flag gaps. With your approval, save useful findings back to the wiki.
- **Check wiki health with Lint.** Run periodic checks for structural problems, duplicates, broken links, and gaps in evidence. Use the findings to keep the wiki consistent as it grows.
- **Work across languages and devices.** Organize notes in Chinese, English, or both. Plain text and relative paths make the wiki easy to move between devices and workflows.

## Audience and use cases

**Who it is for**

- Researchers, developers, and writers who want to build a lasting knowledge base in Obsidian and spend less time organizing notes, applying tags, and maintaining indexes by hand.
- People who use Codex or other local agents to work with their materials and want those agents to follow clear rules and write boundaries.

**Common uses**

- Collect articles, notes, observations, or research materials over time and build a topic-based wiki with cross-references and traceable sources.
- Compare multiple sources, preserve viewpoints, or review progress at intervals. Keep the results in the wiki so future work can build on them.

**Less suitable for**

- People who only need a chat interface for questions and answers and prefer to avoid maintaining local Markdown files and folders.

## Quick start

1. **Get the template.** On GitHub, select **Use this template** to create a repository. Choose **Private** if you plan to store private or sensitive material. You can also download and extract a ZIP from [GitHub Releases](https://github.com/32631999wzc-create/llm-wiki-neon/releases/latest).
2. **Open the vault in Obsidian.** For the repository or the Wallet Only download, open the local folder as a vault. For Wallet + Agent Workspace, open its `vault/` subfolder. Start with [Home](home.md) and [Index](index.md).
3. **Connect your agent.** Open the vault folder as your agent's project. If you downloaded the workspace package, open its outer workspace folder instead. Ask the agent to read the project-root `AGENTS.md` first for workflow and write boundaries.
4. **Start using the wiki.** Put material you want to process in `Clippings/` and ask your agent to run Ingest. You can then ask questions about the wiki or run a read-only check.

## Repository layout

- `AGENTS.md` defines the agent entry point and write boundaries.
- `schema/` contains the file organization, frontmatter, and workflow rules.
- `Clippings/` holds new material awaiting processing.
- `01-Wiki/` holds concepts, entities, methods, knowledge maps, and the update log.
- `02-Sources/` holds Source notes for text, images, audio, and video. Preserved originals go in `_Originals/`.
- `03-Records/` holds personal records and logs.
- `04-Projects/` holds project plans and progress updates.
- `05-Assets/` holds skills, prompts, templates, scripts, and deliverables.
- `home.md` introduces the vault workflow.
- `index.md` is the starting point for navigating the wiki.

## Reference and license

- LLM Wiki Neon adapts [Andrej Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) as a reusable Obsidian vault template.
- The project is released under the [MIT License](LICENSE).
