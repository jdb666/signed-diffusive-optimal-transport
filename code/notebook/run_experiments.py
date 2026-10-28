#!/usr/bin/env python3
"""Run the public geodesic and JKO notebooks reproducibly.

The driver has no project-internal dependency. It invokes Jupyter through the
current Python interpreter, stores executed notebooks in a separate results
directory, and extracts every embedded PNG figure.
"""

from __future__ import annotations

import argparse
import base64
import json
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
# The notebooks are next to this driver, or in notebooks/ of the standalone repository.
NOTEBOOK_DIR = next((d for d in (HERE, HERE.parents[1] / "notebooks") if (d / "OT-GEODESIC.ipynb").is_file()), HERE)
NOTEBOOKS = {
    "geodesic": NOTEBOOK_DIR / "OT-GEODESIC.ipynb",
    "jko": NOTEBOOK_DIR / "OT-JKO.ipynb",
}


def execute_notebook(source: Path, results: Path, timeout: int) -> Path:
    """Execute a notebook and write a separate copy containing its outputs.

    Parameters
    ----------
    source
        Path to the output-free source notebook.
    results
        Directory in which nbconvert writes the executed copy. It is created
        when necessary. nbconvert runs the kernel in the notebook's own folder,
        so relative paths in the notebook refer to that folder.
    timeout
        Maximum execution time for one cell, in seconds.

    Returns
    -------
    pathlib.Path
        Path to ``<source-stem>-executed.ipynb`` in ``results``.

    Raises
    ------
    subprocess.CalledProcessError
        If Jupyter cannot execute or convert the notebook.
    """
    results.mkdir(parents=True, exist_ok=True)
    output_name = f"{source.stem}-executed.ipynb"
    command = [
        sys.executable,
        "-m",
        "jupyter",
        "nbconvert",
        "--to",
        "notebook",
        "--execute",
        str(source),
        "--output",
        output_name,
        "--output-dir",
        str(results),
        f"--ExecutePreprocessor.timeout={timeout}",
    ]
    print(f"Executing {source.name} ...", flush=True)
    subprocess.run(command, cwd=results, check=True)
    return results / output_name


def extract_pngs(executed: Path) -> list[Path]:
    """Extract every embedded PNG display output from a notebook.

    Images are named in notebook output order as
    ``<notebook-stem>-figure-<number>.png``. An ``-executed`` suffix is removed
    from the notebook stem when present.

    Parameters
    ----------
    executed
        Executed notebook containing zero or more ``image/png`` outputs.

    Returns
    -------
    list[pathlib.Path]
        Paths of the PNG files written next to ``executed``.
    """
    notebook = json.loads(executed.read_text(encoding="utf-8"))
    written: list[Path] = []
    for cell in notebook.get("cells", []):
        for output in cell.get("outputs", []):
            payload = output.get("data", {}).get("image/png")
            if payload is None:
                continue
            encoded = "".join(payload) if isinstance(payload, list) else payload
            target = executed.with_name(
                f"{executed.stem.removesuffix('-executed')}-figure-{len(written) + 1}.png"
            )
            target.write_bytes(base64.b64decode(encoded))
            written.append(target)
    return written


def parse_args() -> argparse.Namespace:
    """Parse command-line options for the public experiment driver."""
    parser = argparse.ArgumentParser(
        description="Execute the public certified optimal-transport experiments."
    )
    parser.add_argument(
        "--experiment",
        choices=("all", "geodesic", "jko"),
        default="all",
        help="experiment to run (default: all)",
    )
    parser.add_argument(
        "--results",
        type=Path,
        default=HERE / "results",
        help="output directory (default: PUBLIC/notebook/results)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=7200,
        help="maximum execution time per notebook in seconds (default: 7200)",
    )
    parser.add_argument(
        "--no-extract",
        action="store_true",
        help="do not extract embedded PNG figures",
    )
    return parser.parse_args()


def main() -> None:
    """Execute the selected notebooks and optionally extract their PNGs."""
    args = parse_args()
    selected = NOTEBOOKS if args.experiment == "all" else {
        args.experiment: NOTEBOOKS[args.experiment]
    }
    for source in selected.values():
        if not source.is_file():
            raise FileNotFoundError(source)
        executed = execute_notebook(source, args.results.resolve(), args.timeout)
        print(f"Wrote {executed}")
        if not args.no_extract:
            figures = extract_pngs(executed)
            print(f"Extracted {len(figures)} figure(s)")


if __name__ == "__main__":
    main()
