from importlib.metadata import version

import course_template


def test_package_version_matches_distribution_metadata() -> None:
    assert course_template.__version__ == version("freecampus-course-template")
