"""Run notebooks from top to bottom and compare their results with the saved ones.

    python scripts/check.py            all notebooks
    python scripts/check.py 03 08      only these

Nothing in the repository is changed.
"""

import json
import math
import os
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent


def flatten(value, path=""):
    if isinstance(value, dict):
        for key, item in value.items():
            yield from flatten(item, f"{path}/{key}")
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from flatten(item, f"{path}/{index}")
    else:
        yield path, value


def same(a, b):
    if isinstance(a, str) or isinstance(b, str):
        return a == b
    return math.isclose(a, b, rel_tol=0.05, abs_tol=0.02)


def check(folder):
    notebook = nbformat.read(folder / "analysis.ipynb", as_version=4)
    with tempfile.TemporaryDirectory() as temp:
        client = NotebookClient(notebook, timeout=900, kernel_name="python3",
                                resources={"metadata": {"path": str(folder)}})
        client.execute(env={**os.environ, "MLF_RESULTS": temp})
        found = dict(flatten(json.loads((Path(temp) / "results.json").read_text("utf-8"))))
    saved = dict(flatten(json.loads((folder / "results.json").read_text("utf-8"))))
    if found.keys() != saved.keys():
        return [f"different entries: {sorted(found.keys() ^ saved.keys())}"]
    return [f"{key}: saved {saved[key]}, now {found[key]}" for key in saved if not same(saved[key], found[key])]


def main():
    wanted = tuple(sys.argv[1:])
    folders = [p.parent for p in sorted(ROOT.glob("[0-9][0-9]-*/analysis.ipynb"))]
    folders = [f for f in folders if not wanted or f.name.startswith(wanted)]
    if not folders:
        sys.exit("no matching notebook")
    failed = False
    with ThreadPoolExecutor(max_workers=3) as pool:
        for folder, problems in zip(folders, pool.map(check, folders)):
            print(f"{'FAILED' if problems else 'ok':7}{folder.name}", *problems, sep="\n       " if problems else "")
            failed |= bool(problems)
    sys.exit(failed)


if __name__ == "__main__":
    main()
