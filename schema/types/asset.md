# Asset

Use `type: asset`. Follow [global fields and format](../schema.md), the subtype and status values in [Vocabulary](../vocabulary.yaml), and [protection and supersession](../relations.md).

## Subtypes and sections

| Subtype | Purpose | Required sections or content |
| --- | --- | --- |
| `skill` | Complete agent instructions that can be followed directly | Triggers, inputs, executable instructions, and outputs or acceptance in one file |
| `prompt` | Complete model instructions ready to copy | Prompt body in one file, with variables, inputs and expected output when relevant |
| `template` | Repeatable structure for a human or program to fill | Purpose (用途), Scope (适用范围), Template (模板正文或文件), Completion Rules (填写规则) |
| `script` | Executable code that performs a task or transforms inputs | Function (功能), Environment (运行环境), Inputs and Outputs (输入与输出), Usage (运行方式), Related Code (关联代码) |
| `deliverable` | Reusable finished result that does not fit the other types | Overview (成果说明), Contents (交付内容), Usage Scope (使用范围), Related Project or Source (关联项目或来源) |

Templates, scripts and deliverables can provide the content inline or link to an accessible artifact. Preserve traceable provenance, versions and replacement relationships. Use `05-Assets/<subtype-dir>/YYYY-MM-DD/<title>.md`, with the original `created` date.

## Single-file Skill and Prompt archives

Use `05-Assets/Skills/YYYY-MM-DD/<name> Skill.md` or `05-Assets/Prompts/YYYY-MM-DD/<name> Prompt.md`. Keep the business Frontmatter, one H1, full instructions and necessary usage information together in one Markdown file. A Skill can retain its original `name` and `description` properties. Keep execution instructions complete enough to use directly.

Use the authorized intake path for a multi-file package that cannot safely run as one file. Archive and installation are separate operations. Installing or replacing host components needs its own scope.

## Deduplication and versions

Check Skill and Prompt entries against each other. Compare identity, task, inputs, outputs, execution rules, use case, version and content. Keep distinct tools with independent tasks. For an equivalent Prompt and Skill, preserve one Skill entry and fold in the Prompt's unique usage details. Propose uncertain matches for review.

Archive the confirmed current complete version. Preserve unique evidence and version history under the authorized retention scope. Move redundant guides or originals only under authorization. Verify the active entry, references, complete body and related headings. A formally deprecated Asset preserves its history and successor link.
