"""Fail-closed invariants for the PyPI publication workflow."""

from __future__ import annotations

from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "publish.yml"


def _workflow_text() -> str:
    return WORKFLOW.read_text(encoding="utf-8")


def test_release_backings_are_immutable_and_io_is_exact() -> None:
    text = _workflow_text()
    for commit in (
        "b6f9acf53f7c0e5d060d29449f661d57bf20f464",
        "486b7b19d4069cd7fc6fe3eb107ceee89ff45464",
        "03d9ef07bf4b8f4470e5905d18cf6e95464047dd",
        "58341c932117d5ed1738ffb1483fa0c11b3d857a",
        "52b8e3471e75ba197cfaa2257210d21953c3bfe8",
    ):
        assert f"ref: {commit}" in text
    for requirement in (
        "nirs4all-datasets==0.5.0",
        "nirs4all-recipes==0.3.0",
        "nirs4all-io==0.8.0",
        "nirs4all-formats==0.6.0",
    ):
        assert f'"{requirement}"' in text
    assert "python -m pip install --only-binary=:all:" in text
    assert "-e ./nirs4all-datasets" not in text
    assert "-e ./nirs4all-recipes" not in text
    assert "python -m nirs4all_providers.release_gate --json" in text
    assert "nirs4all_providers.local_release_gate" not in text
    assert "ref: main" not in text


def test_manual_dispatch_cannot_reach_pypi() -> None:
    text = _workflow_text()
    publish = text.split("\n  publish:\n", maxsplit=1)[1]
    assert "dry_run" not in text
    assert "inputs." not in publish
    assert (
        "if: github.event_name == 'release' && github.event.action == 'published' "
        "&& github.event.release.draft == false && github.event.release.prerelease == false"
    ) in publish


def test_upload_requires_tag_sync_and_checks_wheel_and_sdist() -> None:
    publish = _workflow_text().split("\n  publish:\n", maxsplit=1)[1]
    tag_guard = publish.index("nirs4all_providers.version_sync --expected-tag")
    twine_guard = publish.index("python -m twine check")
    upload = publish.index("pypa/gh-action-pypi-publish")
    assert tag_guard < twine_guard < upload
    assert "dist/*.whl" in publish
    assert "dist/*.tar.gz" in publish
