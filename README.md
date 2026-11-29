# FreeCampus Course Template

A Quarto starter for a FreeCampus Community Course, based on the structure of
[FreeCampus Python](https://github.com/freecampus/python). It includes a small
[example course on reading data](docs/courses/reading-data/index.qmd) that you
can preview before replacing it with your own material.

## Start a course repository

Create a repository from this template, or copy its files, including `.github/`
and `.gitignore`, into a new repository. Install [Quarto](https://quarto.org/docs/get-started/)
and run these commands from the repository root.

```sh
quarto preview docs
quarto render docs
```

The rendered website is in `docs/_site/`. The sample uses plain QMD and
needs no additional runtime. For a programming course, you can add runnable
examples or Colab notebooks. Keep the QMD lesson as the source for both the
website and any generated notebooks.

## Adapt the example

1. Replace the website title in `docs/_quarto.yml`, the learner home in
   `docs/index.qmd`, and the audience, prerequisites, and outcomes in your
   course overview. Replace this README with guidance for your contributors.
2. Put the course under `docs/courses/<course-id>/`. Keep an `index.qmd` for
   the course, each milestone, and each unit. Place lessons directly in their
   unit folder and include a `challenge.qmd` in every unit and every milestone.
3. Use lowercase kebab-case for folder and lesson names. Update page links and
   the explicit sidebar in `docs/_quarto.yml` when you rename or add a page.
   Put each challenge after the material it draws on.
4. Give learners an example, a chance to practice, and a way to check their
   work. Use a clear expected result or a runnable check where practical.
   Unit and milestone challenges are ungraded.
5. Keep `freecampus.kind: course` for a single course. For a journey, add a
   second complete course under `docs/courses/`, set `freecampus.kind: journey`,
   and update the home page and sidebar to show both courses and the learning
   order. Keep `freecampus.schema-version: 1`.

Use the [Course Author Guide](https://freecampus.org/course-author-guide/) and
[Lesson Editorial Guidelines](https://freecampus.org/lesson-editorial-guidelines/)
when writing material. For CI errors, see the
[course structure checker troubleshooting guide](https://github.com/freecampus/freecampus-course-check/blob/main/TROUBLESHOOTING.md).

## Publish to GitHub Pages

The included workflow validates course structure and renders the site on pull
requests and pushes to `main`.

To publish, set **Settings → Pages → Source** to **GitHub Actions** in your
course repository. In the **Actions** tab, run the **Course website** workflow
on `main`. Repeat that step when you want to publish updates.

## License

This template is licensed under [Creative Commons Attribution-ShareAlike 4.0
International (CC BY-SA 4.0)](LICENSE). The structure follows
[FreeCampus Python](https://github.com/freecampus/python). The sample content
was written for this template.
