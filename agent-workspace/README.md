# LLM Wiki Neon Agent Workspace

Open this folder as your Agent project. In Obsidian, open its `vault/` subfolder separately as a vault. The ZIP includes a blank Neon vault, so this layout works immediately after extraction.

## Connect an existing vault

1. Copy [neon.workspace.example.yml](neon.workspace.example.yml) to `neon.workspace.yml` in this folder.
2. Set `vault_path` to the existing Neon vault's folder. Paths relative to this workspace and absolute paths are both accepted. For a sibling vault, use a quoted value such as `"../My Neon Vault"`.
3. Grant the Agent read access to the selected directory using the host's file access controls. Grant write access only when needed for tasks you authorize. Open the same directory in Obsidian.

If the local configuration exists, the Agent uses its selected path. Remove the local override only if you intend to use the bundled `vault/` again. If a selected vault cannot be reached, correct the path or access and retry.

## Start the Agent

- **Codex.** Open this folder as a project. Its root [AGENTS.md](AGENTS.md) loads the Vault instructions and schema as required for each task.
- **Other Agents.** Open this workspace in an Agent with file tools. Load the same `AGENTS.md` using its project-instructions feature, or tell it to read that file at the start of the session. For a remote runner, give it an accessible vault folder and decide how reviewed changes are written back. Connecting a model alone provides no file access.

For the first run, ask the Agent to identify the vault path and list the root map links from its `index.md` in read-only mode. See [Workflows](WORKFLOWS.md) for examples in English and Chinese. Keep the workspace and vault private if you add private data. If you use Git, keep the local path override out of commits.

## License

MIT License. See the included `LICENSE` file.
