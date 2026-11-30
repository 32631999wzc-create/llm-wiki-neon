"""Build the two Neon release archives from tracked files at a Git commit."""

import argparse
from datetime import datetime, timezone
from pathlib import Path
import stat
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


REPO = Path(__file__).resolve().parents[1]
VAULT_FILES = (
    ".gitignore",
    "01-Wiki/Concepts/.gitkeep",
    "01-Wiki/Entities/.gitkeep",
    "01-Wiki/Maps/.gitkeep",
    "01-Wiki/Methods/.gitkeep",
    "01-Wiki/update-log.md",
    "02-Sources/Audio-Video/.gitkeep",
    "02-Sources/Text-Image/.gitkeep",
    "02-Sources/_Originals/.gitkeep",
    "03-Records/Logs/.gitkeep",
    "04-Projects/.gitkeep",
    "05-Assets/Deliverables/.gitkeep",
    "05-Assets/Prompts/.gitkeep",
    "05-Assets/Scripts/.gitkeep",
    "05-Assets/Skills/.gitkeep",
    "05-Assets/Templates/.gitkeep",
    "AGENTS.md",
    "Clippings/.gitkeep",
    "Clippings/Asset-Intake/.gitkeep",
    "LICENSE",
    "README.md",
    "home.md",
    "index.md",
    "schema/ingest.md",
    "schema/relations.md",
    "schema/schema.md",
    "schema/types/asset.md",
    "schema/types/project.md",
    "schema/types/record.md",
    "schema/types/source.md",
    "schema/types/wiki.md",
    "schema/vocabulary.yaml",
    "schema/writing.md",
)
WORKSPACE_FILES = (
    "agent-workspace/.gitignore",
    "agent-workspace/AGENTS.md",
    "agent-workspace/README.md",
    "agent-workspace/WORKFLOWS.md",
    "agent-workspace/neon.workspace.example.yml",
)


def read_commit(commit):
    ref = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", commit + "^{commit}"],
        cwd=REPO,
        text=True,
    ).strip()
    paths = VAULT_FILES + WORKSPACE_FILES
    tree = subprocess.check_output(
        ["git", "ls-tree", "-r", "-z", ref, "--", *paths], cwd=REPO
    ).decode("utf-8")
    timestamp = int(subprocess.check_output(
        ["git", "show", "-s", "--format=%ct", ref], cwd=REPO, text=True
    ))
    date_time = datetime.fromtimestamp(timestamp, timezone.utc).timetuple()[:6]
    release_files = {}
    for entry in tree.rstrip("\0").split("\0"):
        metadata, name = entry.split("\t", 1)
        mode, kind, object_id = metadata.split()
        if kind != "blob" or not stat.S_ISREG(int(mode, 8)):
            raise ValueError(f"Release file must be a regular file: {name}")
        # Git checkout and archive filters can change line endings. Use the blob bytes.
        data = subprocess.check_output(["git", "cat-file", "blob", object_id], cwd=REPO)
        release_files[name] = (date_time, data)
    if set(release_files) != set(paths) or len(set(paths)) != len(paths):
        raise ValueError("Git tree does not match the release file list")
    return release_files


def write_zip(output, contents, paths):
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as package:
        for destination, source in sorted(paths):
            date_time, data = contents[source]
            entry = ZipInfo(destination, date_time)
            entry.create_system = 3
            entry.external_attr = (stat.S_IFREG | 0o644) << 16
            package.writestr(entry, data, compress_type=ZIP_DEFLATED)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD", help="Git commit to package")
    parser.add_argument("--output", type=Path, required=True, help="ZIP output directory")
    args = parser.parse_args()

    contents = read_commit(args.ref)
    args.output.mkdir(parents=True, exist_ok=True)

    vault_name = "llm-wiki-neon-wallet-only"
    vault_paths = [(f"{vault_name}/{name}", name) for name in VAULT_FILES]
    write_zip(args.output / f"{vault_name}.zip", contents, vault_paths)

    workspace_name = "llm-wiki-neon-wallet-agent-workspace"
    workspace_paths = [(f"{workspace_name}/vault/{name}", name) for name in VAULT_FILES]
    workspace_paths.extend(
        (f"{workspace_name}/{Path(name).name}", name) for name in WORKSPACE_FILES
    )
    workspace_paths.append((f"{workspace_name}/LICENSE", "LICENSE"))
    write_zip(args.output / f"{workspace_name}.zip", contents, workspace_paths)


if __name__ == "__main__":
    main()
