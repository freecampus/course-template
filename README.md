# FreeCampus Course Template

A Quarto starter for a FreeCampus Community Course, based on
[FreeCampus Python](https://github.com/freecampus/python). It includes an
[example course on reading data](docs/courses/reading-data/index.qmd) with a
lesson, unit challenge, milestone challenge, practice notebook, and PDF edition.

Learners can choose **Install app** on the home page or in a page footer. The
app opens the online course from the home screen. The PDF is available
separately for offline reading.

## Preview the course

Install [Conda](https://docs.conda.io/) and create the authoring environment. On
Windows, use WSL for the Bash-based tasks.

```sh
conda env create --file conda.yaml
conda activate freecampus-course
poetry install
poetry run makim docs.preview
```

Run `poetry run makim docs.build` to build the site in `docs/_site/` without
starting the preview server. Authors who manage their own environment can
install Python 3.10–3.13, Poetry 2.5.2, Node.js 22 or later, Bash, and Quarto
1.11.9 instead of creating the Conda environment.

## Adapt the example

1. Create a repository from this template or copy the files into a new
   repository. Update the learner home, the site and book titles, and your
   course audience, prerequisites, and outcomes.
2. Under `docs/courses/<course-id>/`, give the course, each milestone, and each
   unit an `index.qmd`. Put lessons directly in each unit folder. Give every
   unit and milestone a `challenge.qmd`.
3. Use lowercase kebab-case for folder and lesson names. Update page links, the
   sidebar in `docs/_quarto.yml`, and the reading order in
   `docs/_quarto-book.yml` when you rename or add pages.
4. Give learners a concrete example, a chance to practice, and a way to check
   their results. Use the [lesson](docs/_templates/lesson.qmd),
   [unit challenge](docs/_templates/unit-challenge.qmd), and
   [milestone challenge](docs/_templates/milestone-challenge.qmd) authoring
   templates. Community courses and their challenges are ungraded.
5. Keep `freecampus.kind: course` for a single course. For a journey, add a
   second complete course, set `freecampus.kind: journey`, and update the home
   page, sidebar, and book order. Keep `freecampus.schema-version: 1`.
6. Set `name`, `short_name`, and `description` in
   [the web app manifest](docs/manifest.webmanifest). Keep the relative
   `start_url` and `scope` so each course gets its own app under its deployed
   path. Test **Install app** over HTTPS or on localhost. Browsers without an
   install prompt open the [installation guide](docs/install.html).

Use the [Course Author Guide](https://freecampus.org/course-author-guide/) and
[Lesson Editorial Guidelines](https://freecampus.org/lesson-editorial-guidelines/)
when writing material.

## Course downloads

To generate a Colab-compatible practice notebook, set a unique
`colab_notebook: notebooks/<path>.ipynb` in a lesson's front matter. Use
runnable Quarto Python fences (`{python}`) and follow the example lesson's
pattern for including `docs/_includes/colab-link.qmd`. Use
`poetry run makim docs.site` to render the website and build the opted-in
notebooks. Learners can download them and open them in Colab or Jupyter.

The `poetry run makim docs.pdf` task renders the same QMD files using the Typst
book profile and checks the resulting download. Keep the book order aligned with
the course sequence.

## Contributor checks

Run `poetry run makim all.ci` for pre-commit, Prettier, Ruff, mypy, pytest, the
optional Python package build, and the website and downloads. Install the Git
hooks with `poetry run pre-commit install`. See the
[structure checker troubleshooting guide](https://github.com/freecampus/freecampus-course-check/blob/main/TROUBLESHOOTING.md)
for course structure errors.

If you build a package for your course, rename the project and sample module in
`pyproject.toml`, `src/course_template/`, and the package test, then run
`poetry lock`. The Release workflow leaves package publishing disabled.

## Publish to GitHub Pages

The **Documentation** workflow builds the site and PDF on every pull request.
Only pushes to `main` and manual runs on `main` publish the contents of
`docs/_site/` to `gh-pages`.

1. Wait for the first successful **Documentation** run on `main` to create
   `gh-pages`. You can also start it from **Actions → Documentation → Run
   workflow**.
2. In **Settings → Pages → Build and deployment**, choose **Deploy from a
   branch**.
3. Select `gh-pages` and `/ (root)`, then click **Save**.

Edit sources on `main` through pull requests. Each deployment replaces the
generated branch and its history.

## License

The template and example course are licensed under
[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE).
See [upstream notices](LICENSES/README.md) for infrastructure adapted from
FreeCampus Python.
