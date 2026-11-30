"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import cronix


def test_version_is_set() -> None:
    assert cronix.__version__
