"""Render the printable course from the same Quarto sources as the website."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

DOCS = Path("docs")
BOOK = DOCS / "_book" / "course.pdf"
PUBLISHED_PDF = DOCS / "downloads" / BOOK.name


def main() -> None:
    """Build the Typst book and stage it in the website downloads directory."""
    subprocess.run(
        ["quarto", "render", str(DOCS), "--profile", "book", "--to", "typst"],
        check=True,
    )
    PUBLISHED_PDF.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(BOOK, PUBLISHED_PDF)
    print(f"Staged {PUBLISHED_PDF}")


if __name__ == "__main__":
    main()
