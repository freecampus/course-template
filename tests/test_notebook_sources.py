from pathlib import Path

import pytest

from scripts.build_colab_notebooks import notebook_sources


def save_lesson(root: Path, name: str, notebook: str) -> None:
    lessons = root / "courses" / "sample" / "milestones" / "first" / "units" / "start"
    lessons.mkdir(parents=True, exist_ok=True)
    (lessons / name).write_text(
        f"---\ntitle: Example\ncolab_notebook: {notebook}\n---\n\nPractice.\n",
        encoding="utf-8",
    )


def test_notebooks_follow_lesson_metadata(tmp_path: Path) -> None:
    save_lesson(tmp_path, "example.qmd", "notebooks/sample/example.ipynb")
    notebooks = notebook_sources(tmp_path)
    assert list(notebooks) == [Path("notebooks/sample/example.ipynb")]
    (notebook,) = notebooks.values()
    assert notebook.source.name == "example.qmd"
    assert notebook.title == "Example"


@pytest.mark.parametrize("path", ["../example.ipynb", "notebooks/../outside.ipynb"])
def test_notebook_paths_must_stay_in_site_notebooks(tmp_path: Path, path: str) -> None:
    save_lesson(tmp_path, "example.qmd", path)
    with pytest.raises(ValueError, match="colab_notebook"):
        notebook_sources(tmp_path)


def test_lessons_cannot_overwrite_the_same_notebook(tmp_path: Path) -> None:
    save_lesson(tmp_path, "one.qmd", "notebooks/same.ipynb")
    save_lesson(tmp_path, "two.qmd", "notebooks/same.ipynb")
    with pytest.raises(ValueError, match="also used"):
        notebook_sources(tmp_path)
