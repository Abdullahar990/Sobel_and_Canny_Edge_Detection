import json
import os
from pathlib import Path

import matplotlib
import pytest

matplotlib.use("Agg")
import cv2
import numpy as np

HERE = Path(__file__).parent


@pytest.fixture(scope="module")
def nb():
    """Runs the notebook's own code cells and returns its variables."""
    os.chdir(HERE)
    names = {}
    for cell in json.loads((HERE / "Sobel_and_Canny_Edge_Detection.ipynb").read_text())["cells"]:
        if cell["cell_type"] == "code":
            exec("".join(cell["source"]), names)
    return names


def test_gradient_is_scaled_to_full_range(nb):
    assert nb["normalize_G"].max() == 255
    assert nb["normalize_G"].shape == nb["gray_image"].shape


def test_canny_marks_a_small_part_as_edges(nb):
    assert set(np.unique(nb["edge"])) == {0, 255}
    assert (nb["edge"] == 255).mean() < 0.25
