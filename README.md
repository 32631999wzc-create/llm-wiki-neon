# LLM Wiki Neon

A durable, evidence-linked wiki template for **Obsidian**, **Codex**, and other LLM agents with local file access.

The wiki uses plain Markdown and YAML. You can browse and navigate it in Obsidian without community plugins or a separate service. The project rules guide your agent as it organizes material, connects related notes, and maintains the wiki over time. Each round of work builds on a growing body of reusable knowledge.

## Turn saved inspiration into reusable workflows

You've bookmarked dozens of videos on Xiaohongshu, TikTok, Douyin, Bilibili, Facebook, and YouTube. Some explain how to structure a short video. Others break down an editing technique or show how to review a post after it goes live. By the time you're ready to make your next video, finding the right clips and piecing together their advice can take longer than filming.

Bring the notes, links, or transcripts you want to keep into Obsidian. Ask your agent to organize them using Neon's rules. It can record where each idea came from, turn the steps supported by the material into a pre-publish checklist, and link each step to the concept behind it. Keep examples alongside the checklist and use a topic map to find them when you want to revisit a technique.

As you try the techniques and bring in new examples, ask your agent to update the workflow and check for duplicate notes, broken links, and gaps in the evidence. Over time, your wiki gives you a record of what worked, a method you can use again, and material you can adapt for your own projects.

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

### 1. Install Obsidian

[Download Obsidian](https://obsidian.md/download) for your computer and launch it. If you use an Obsidian account, sign in under **Settings → General**. Opening a local vault works without signing in.

### 2. Copy one setup prompt

Paste the prompt for the setup you want into a local agent that can download files and write to your computer, such as Codex. If you prefer to set it up yourself, download [Vault Only](https://github.com/32631999wzc-create/llm-wiki-neon/releases/latest/download/llm-wiki-neon-wallet-only.zip) or [Vault + Agent Workspace](https://github.com/32631999wzc-create/llm-wiki-neon/releases/latest/download/llm-wiki-neon-wallet-agent-workspace.zip) and extract it into a new folder.

#### Vault Only

```text
Help me set up LLM Wiki Neon as a standalone Obsidian vault.

1. Download and extract this GitHub release ZIP into a new folder in my current workspace, or use a location I specify.
   https://github.com/32631999wzc-create/llm-wiki-neon/releases/latest/download/llm-wiki-neon-wallet-only.zip
2. Identify the extracted vault root. Verify that it contains home.md, index.md, AGENTS.md, schema/schema.md, and Clippings/.
3. If you can control Obsidian on this computer, open that verified folder as a vault. Ask before overwriting files or modifying an existing vault.
4. Tell me the absolute vault path and whether you opened it. If you cannot download, extract, or open it, tell me which step I need to complete and give me the exact URL or folder path.
```

#### Vault + Agent Workspace

```text
Help me set up LLM Wiki Neon as an agent project with a bundled Obsidian vault.

1. Download and extract this GitHub release ZIP into a new folder in my current workspace, or use a location I specify.
   https://github.com/32631999wzc-create/llm-wiki-neon/releases/latest/download/llm-wiki-neon-wallet-agent-workspace.zip
2. Use the outer folder as the agent project. Read its AGENTS.md and confirm it points to the bundled vault/ by default. Verify vault/AGENTS.md, vault/schema/schema.md, vault/Clippings/, and vault/home.md. Read the vault's AGENTS.md for its own rules.
3. If your tools support it, open the outer folder as the agent project and open its vault/ subfolder in Obsidian. Ask before overwriting files or modifying an existing vault.
4. Tell me both absolute paths, what you opened, and any step I need to finish. If you cannot download or extract the ZIP, give me the download URL and tell me where to extract it.
```

For a Git-backed vault, choose **Use this template** on GitHub and clone the repository you create. Choose **Private** if it will hold private notes.

### 3. Open the prepared vault

In Obsidian's vault switcher, choose **Open folder as vault** if the agent hasn't already opened it. Select the folder containing `home.md`. For Vault + Agent Workspace, that is the `vault/` subfolder. Open the outer folder separately in Codex or your other agent if you haven't already.

Open [Home](home.md) and [Index](index.md) to check the setup. To try your first Ingest, put a note in `Clippings/` and ask the agent to process it using the vault's `AGENTS.md`.

## Recommended Obsidian plugins and capture tools

Neon can be browsed in Obsidian and maintained with an external agent such as Codex using plain Markdown and YAML. The four tools below are optional.

| Tool | Role | How it fits Neon |
| --- | --- | --- |
| [**Obsidian Web Clipper**](https://obsidian.md/clipper) | Browser capture | The official browser extension saves articles, highlights, and web pages as Markdown. Configure a capture template to save clips to `Clippings/`. |
| [**Bi Ji Tong Bu (笔记同步助手)**](https://community.obsidian.md/plugins/wechat-note-helper) | Mobile and cross-app capture | The recommended mobile intake option. Forward supported posts, messages, or files through the Note Sync Helper service, then route the synced notes into `Clippings/` for review and Ingest. It uses a third-party sync service. |
| [**Chatting with AI**](https://github.com/o1xhack/obsidian-chatting) | In-vault conversation and editing | Find and query notes, work on drafts, or apply authorized edits inside Obsidian. It supports vault conventions through `AGENTS.md`. |
| [**LLM Hub**](https://github.com/takeshy/obsidian-llm-hub) | Local models and semantic search | Set it up when you want to use a local model or search the vault semantically with RAG. For fully local RAG, configure both a local generation model and a local embedding endpoint. [See how LLM Hub handles vault data](https://github.com/takeshy/obsidian-llm-hub/blob/main/docs/okf/llm-hub-help/operations/privacy-data-flow.md). |

**How the pieces fit together.** Capture tools feed `Clippings/`. Ingest follows [AGENTS.md](AGENTS.md) and the [Schema](schema/schema.md) to preserve originals, create Source notes, and update linked Wiki pages and maps. Use Query to find evidence and Lint to inspect the vault. Chatting with AI provides an in-Obsidian way to work with the files, and LLM Hub can add semantic search when needed.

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
