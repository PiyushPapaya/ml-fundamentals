"""Each notebook saves its main numbers so that a re-run can be compared with them."""

import json
import os
from pathlib import Path


def save(**values):
    """Write results.json next to the notebook, or to $MLF_RESULTS during a check."""
    folder = Path(os.environ.get("MLF_RESULTS", Path.cwd()))
    path = folder / "results.json"
    path.write_text(json.dumps(values, indent=2, default=float) + "\n", encoding="utf-8")
