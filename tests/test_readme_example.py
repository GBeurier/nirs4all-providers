"""The first example of the README runs with the real packages, on a small dataset in place of the download."""
from __future__ import annotations

from pathlib import Path

import pytest


def test_the_first_example_of_the_readme_runs(tmp_path, monkeypatch, capsys):
    recipes = pytest.importorskip("nirs4all_recipes")
    datasets = pytest.importorskip("nirs4all_datasets")
    nirs4all = pytest.importorskip("nirs4all")
    if not hasattr(nirs4all, "get_keyword_registry"):
        pytest.skip("needs nirs4all 1.11")
    if not any(row["id"] == "core_portable_snv_savgol_pls" for row in recipes.list()):
        pytest.skip("needs the catalogue of Recipes")
    import numpy as np

    draw, axis = np.random.default_rng(3), np.arange(1100, 1300, 4)
    amount = draw.uniform(8, 16, 60)
    spectra = 1 + 0.04 * amount[:, None] * np.exp(-(((axis - 1150) / 20) ** 2)) + np.exp(-(((axis - 1250) / 20) ** 2))
    spectra += draw.normal(0, 0.001, spectra.shape)
    np.savetxt(tmp_path / "X.csv", spectra, delimiter=";", header=";".join(map(str, axis)), comments="")
    np.savetxt(tmp_path / "Y.csv", amount, header="moisture", comments="")

    class Dataset:
        """What a dataset of nirs4all-datasets offers to IO."""

        def to_io_spec(self):
            return {"train_x": str(tmp_path / "X.csv"), "train_y": str(tmp_path / "Y.csv")}

    monkeypatch.setattr(datasets, "get", lambda name, **options: Dataset())
    monkeypatch.chdir(tmp_path)
    readme = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8")
    exec(compile(readme.split("```python\n")[1].split("```")[0], "README.md", "exec"), {})

    assert float(capsys.readouterr().out.split()[-1]) < 0.5
