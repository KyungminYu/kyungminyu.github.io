#!/usr/bin/env python3
"""Publish only the Obsidian Concept folder into the Jekyll collection.

This script intentionally does not run git commit or git push. Generated files
are marked and tracked in a manifest so unrelated files are never deleted.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import fcntl
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path


DEFAULT_SOURCE = (
    Path.home()
    / "Library/Mobile Documents/iCloud~md~obsidian/Documents/Note taking/20. Notes"
)
DEFAULT_REPO = Path(__file__).resolve().parents[1]
GENERATED_MARKER = "<!-- Generated concept. Do not edit this copy. -->"
WIKILINK_RE = re.compile(r"(!?)\[\[([^\]]+)\]\]")


def slugify(title: str) -> str:
    value = unicodedata.normalize("NFC", title).strip().lower()
    value = re.sub(r"[\\/:*?\"<>|#%{}]", "-", value)
    value = re.sub(r"\s+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-.")
    return value or "concept"


def yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def split_front_matter(text: str) -> tuple[list[str], str]:
    if not text.startswith("---\n"):
        return [], text
    end = text.find("\n---\n", 4)
    if end == -1:
        return [], text
    lines = text[4:end].splitlines()
    body = text[end + 5 :]
    preserved = [
        line
        for line in lines
        if not re.match(r"^(layout|title|permalink|source_note|folder|updated_at):\s*", line)
    ]
    return preserved, body


def convert_wikilinks(
    text: str, url_by_target: dict[str, str], warnings: list[str], source_name: str
) -> str:
    # Attachments are private source material. Remove any line that references a
    # PDF instead of exposing its filename or leaving a broken public link.
    kept_lines: list[str] = []
    for line in text.splitlines(keepends=True):
        if ".pdf" in line.lower():
            warnings.append(f"{source_name}: removed private PDF reference")
            continue
        kept_lines.append(line)
    text = "".join(kept_lines)

    def replace(match: re.Match[str]) -> str:
        embed = match.group(1) == "!"
        raw = match.group(2).replace(r"\|", "|")
        target_and_anchor, sep, label = raw.partition("|")
        target, anchor_sep, anchor = target_and_anchor.partition("#")
        target = unicodedata.normalize("NFC", target.strip())
        label = label.strip() if sep else (anchor.strip() if anchor_sep else target)

        if embed:
            warnings.append(f"{source_name}: skipped Obsidian embed [[{raw}]]")
            return label

        # Match full relative path first (e.g. "Algorithm/DP"), then fallback to stem.
        target_no_ext = target[:-3] if target.lower().endswith(".md") else target
        url_path = url_by_target.get(target_no_ext) or url_by_target.get(Path(target_no_ext).stem)
        if url_path is None:
            warnings.append(f"{source_name}: private or missing link [[{raw}]] kept as text")
            return label

        suffix = ""
        if anchor_sep and anchor.strip():
            suffix = "#" + slugify(anchor)
        # Avoid Liquid filters here: their `|` character breaks Markdown table
        # parsing when a wikilink appears inside a table cell.
        return f"[{label}]({url_path}{suffix})"

    return WIKILINK_RE.sub(replace, text)


def build_concept_paths(files: list[Path], source: Path) -> tuple[dict[Path, tuple[str, str, str]], dict[str, str]]:
    """Map each source file to (folder, relative_file_path, permalink) and wikilink targets."""
    meta_by_file: dict[Path, tuple[str, str, str]] = {}
    url_by_target: dict[str, str] = {}
    used_rel_paths: set[str] = set()

    for path in files:
        rel = path.relative_to(source)
        folder_parts = [
            unicodedata.normalize("NFC", part)
            for part in rel.parent.parts
            if part not in ("", ".")
        ]
        folder = "/".join(folder_parts)
        folder_slug_prefix = "/".join(slugify(part) for part in folder_parts)

        title = unicodedata.normalize("NFC", path.stem)
        slug = slugify(title)
        rel_dir = f"_concepts/{folder_slug_prefix}" if folder_slug_prefix else "_concepts"
        url_dir = f"/notes/{folder_slug_prefix}" if folder_slug_prefix else "/notes"

        candidate = f"{rel_dir}/{slug}.md"
        if candidate in used_rel_paths:
            digest = hashlib.sha1(rel.as_posix().encode("utf-8")).hexdigest()[:8]
            slug = f"{slug}-{digest}"
            candidate = f"{rel_dir}/{slug}.md"

        used_rel_paths.add(candidate)
        permalink = f"{url_dir}/{slug}/"
        meta_by_file[path] = (folder, candidate, permalink)

        rel_no_ext = unicodedata.normalize("NFC", rel.with_suffix("").as_posix())
        url_by_target[rel_no_ext] = permalink
        url_by_target.setdefault(title, permalink)

    return meta_by_file, url_by_target


def prune_empty_dirs(root: Path) -> None:
    if not root.is_dir():
        return
    for subdir in sorted(root.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if subdir.is_dir():
            try:
                subdir.rmdir()
            except OSError:
                pass


def sync(source: Path, repo: Path, check: bool, allow_empty: bool) -> int:
    source = source.expanduser().resolve()
    repo = repo.expanduser().resolve()
    destination = repo / "_concepts"
    manifest_path = repo / ".concept-sync-manifest.json"

    if not source.is_dir():
        print(f"ERROR: source folder does not exist: {source}", file=sys.stderr)
        return 2
    if not (repo / ".git").is_dir():
        print(f"ERROR: destination is not the expected Git repository: {repo}", file=sys.stderr)
        return 2

    files = sorted(source.rglob("*.md"), key=lambda p: unicodedata.normalize("NFC", str(p)))

    previous: set[str] = set()
    if manifest_path.exists():
        try:
            previous = set(json.loads(manifest_path.read_text(encoding="utf-8")).get("files", []))
        except (json.JSONDecodeError, OSError):
            print("ERROR: invalid concept sync manifest; refusing to delete files", file=sys.stderr)
            return 2

    if not files and previous and not allow_empty:
        print(
            "ERROR: source temporarily returned zero Markdown files; "
            "refusing to remove generated concepts",
            file=sys.stderr,
        )
        return 2

    meta_by_file, url_by_target = build_concept_paths(files, source)
    warnings: list[str] = []
    outputs: dict[str, str] = {}

    for path in files:
        title = unicodedata.normalize("NFC", path.stem)
        folder, relative, permalink = meta_by_file[path]
        rel_source = unicodedata.normalize("NFC", path.relative_to(source).as_posix())
        updated_at = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")
        raw = path.read_text(encoding="utf-8")
        preserved_front_matter, body = split_front_matter(raw)
        body = convert_wikilinks(body, url_by_target, warnings, rel_source)
        front_matter = [
            "---",
            f"title: {yaml_string(title)}",
            f"permalink: {permalink}",
            f"source_note: {yaml_string(rel_source)}",
            f"updated_at: {yaml_string(updated_at)}",
        ]
        if folder:
            front_matter.append(f"folder: {yaml_string(folder)}")
        front_matter.extend(
            [
                *preserved_front_matter,
                "---",
                GENERATED_MARKER,
                "",
                "",
            ]
        )
        outputs[relative] = "\n".join(front_matter) + body.lstrip("\n")

    changed: list[str] = []
    removed = sorted(previous - set(outputs))
    for relative, content in outputs.items():
        target = repo / relative
        old = target.read_text(encoding="utf-8") if target.exists() else None
        if old != content:
            changed.append(relative)
            if not check:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")

    if not check:
        for relative in removed:
            target = repo / relative
            if target.is_file() and GENERATED_MARKER in target.read_text(encoding="utf-8")[:500]:
                target.unlink()
        prune_empty_dirs(destination)
        manifest = {"files": sorted(outputs)}
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    mode = "CHECK" if check else "SYNC"
    print(f"{mode}: {len(outputs)} concepts; {len(changed)} changed; {len(removed)} removed")
    for warning in warnings:
        print(f"WARNING: {warning}")
    return 1 if check and (changed or removed) else 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--repo", type=Path, default=DEFAULT_REPO)
    parser.add_argument("--check", action="store_true")
    parser.add_argument(
        "--publish",
        action="store_true",
        help="commit generated concept changes and push them to origin/main",
    )
    parser.add_argument(
        "--allow-empty",
        action="store_true",
        help="allow an intentionally empty source folder to remove all generated concepts",
    )
    args = parser.parse_args()
    lock_path = args.repo.expanduser().resolve() / ".git" / "concept-sync.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("w") as lock_file:
        fcntl.flock(lock_file, fcntl.LOCK_EX)
        result = sync(args.source, args.repo, args.check, args.allow_empty)
        if result != 0 or args.check or not args.publish:
            return result

        repo = args.repo.expanduser().resolve()
        generated_paths = [".concept-sync-manifest.json", "_concepts"]
        subprocess.run(["git", "add", "--", *generated_paths], cwd=repo, check=True)
        diff = subprocess.run(
            ["git", "diff", "--cached", "--quiet", "--", *generated_paths],
            cwd=repo,
            check=False,
        )
        if diff.returncode == 0:
            print("PUBLISH: no generated changes to commit")
            return 0
        if diff.returncode != 1:
            return diff.returncode
        subprocess.run(
            ["git", "commit", "-m", "Sync Obsidian concepts", "--", *generated_paths],
            cwd=repo,
            check=True,
        )
        subprocess.run(["git", "push", "origin", "main"], cwd=repo, check=True)
        print("PUBLISH: pushed generated concepts to origin/main")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
