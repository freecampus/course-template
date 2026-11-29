# AGENTS.md

This repository is a reusable FreeCampus Community Course starter. Keep lessons
and challenges in QMD, and use the example course to demonstrate conventions
that apply beyond its subject.

## Sources and builds

- Organize each course into milestones, units, and lessons. Include a unit
  challenge in every unit and a milestone challenge in every milestone.
- Update the explicit sidebar in `docs/_quarto.yml` when adding or moving pages.
  Update `docs/_quarto-book.yml` for changes to the printable reading order.
- Keep notebook examples in their source QMD. A page opts in with
  `colab_notebook: notebooks/<path>.ipynb`. Use Quarto's executable Python
  fences for notebook code and verify that code is usable when run from top to
  bottom.
- Website builds leave lesson code unevaluated by default. Run examples
  separately when editing them. Use expected results, assertions, and feedback
  that help learners check their understanding.
- Keep generated HTML, PDFs, notebooks, and build caches out of Git.
- Use the
  [FreeCampus Course Author Guide](https://freecampus.org/course-author-guide/)
  and
  [Lesson Editorial Guidelines](https://freecampus.org/lesson-editorial-guidelines/).

## Checks

Run the checks for the files you change. Use `poetry run makim all.ci` for the
full local suite and `poetry check --lock` after dependency changes. GitHub CI
also runs the FreeCampus course structure checker. Keep the package and release
configuration consistent if renaming the sample Python package.
