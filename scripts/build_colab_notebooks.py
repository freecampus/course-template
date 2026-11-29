"""Generate downloadable Python notebooks from opted-in Quarto lessons."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

import yaml

SOURCE_DIR = Path("docs")
FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---(?:\n|\Z)", re.DOTALL)
NOTEBOOK_PATH = re.compile(
    r"notebooks/(?:[a-z0-9][a-z0-9-]*/)*[a-z0-9][a-z0-9-]*\.ipynb"
)


@dataclass(frozen=True)
class NotebookSource:
    source: Path
    title: str


def notebook_sources(source_dir: Path) -> dict[Path, NotebookSource]:
    """Map each opted-in notebook path to its single Quarto source."""
    sources: dict[Path, NotebookSource] = {}
    for source in sorted((source_dir / "courses").rglob("*.qmd")):
        if any(
            part.startswith((".", "_")) for part in source.relative_to(source_dir).parts
        ):
            continue
        match = FRONT_MATTER.match(source.read_text(encoding="utf-8"))
        metadata = yaml.safe_load(match[1]) if match else None
        if not isinstance(metadata, dict) or "colab_notebook" not in metadata:
            continue
        path = metadata["colab_notebook"]
        if not isinstance(path, str) or not NOTEBOOK_PATH.fullmatch(path):
            raise ValueError(f"{source}: colab_notebook must be notebooks/<name>.ipynb")
        target = Path(path)
        if target in sources:
            raise ValueError(
                f"{source}: notebook path is also used by {sources[target].source}"
            )
        title = metadata.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"{source}: a notebook lesson needs a title")
        sources[target] = NotebookSource(source, title)
    return sources


def build_notebooks(source_dir: Path, output_dir: Path) -> int:
    """Convert opted-in QMD sources using Quarto's notebook converter."""
    sources = notebook_sources(source_dir)
    for path, source in sources.items():
        output = output_dir / path
        output.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ["quarto", "convert", str(source.source), "-o", str(output)], check=True
        )

        notebook = json.loads(output.read_text(encoding="utf-8"))
        # Keep site-only syntax out of the Markdown cells.
        for index, cell in enumerate(notebook["cells"]):
            if cell["cell_type"] != "markdown":
                continue
            markdown = "".join(cell["source"])
            if index == 0:
                body = FRONT_MATTER.sub("", markdown).lstrip("\n")
                markdown = f"# {source.title}\n\n{body}"
            markdown = re.sub(r"\{\{<\s*include\s+[^>]+>\}\}", "", markdown)
            markdown = re.sub(r"^:::[^\n]*\n?", "", markdown, flags=re.MULTILINE)
            cell["source"] = markdown.rstrip().splitlines(True)
        output.write_text(
            json.dumps(notebook, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    return len(sources)


def main() -> None:
    """Build notebooks from the course website sources."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, default=SOURCE_DIR)
    parser.add_argument("--output-dir", type=Path, default=SOURCE_DIR)
    args = parser.parse_args()
    count = build_notebooks(args.source_dir, args.output_dir)
    print(f"Built {count} practice notebook(s) in {args.output_dir}")


if __name__ == "__main__":
    main()
