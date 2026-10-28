"""Locate the bundled PUBLIC tree, or an explicitly selected checkout."""
from pathlib import Path
import os
HERE=Path(__file__).resolve().parent

def public_root():
    candidates=[]
    if os.environ.get('SIGNED_DIFFUSIVE_PUBLIC'):
        candidates.append(Path(os.environ['SIGNED_DIFFUSIVE_PUBLIC']).expanduser())
    candidates += [HERE.parent/'PUBLIC', HERE.parents[2]/'antidiffusive-optimal-transport'/'PUBLIC']
    for path in candidates:
        if (path/'notebook').is_dir() and (path/'ipm_clarabel').is_dir():
            return path.resolve()
    raise FileNotFoundError('Keep PUBLIC beside dr-ipm-evidence, or set SIGNED_DIFFUSIVE_PUBLIC.')
