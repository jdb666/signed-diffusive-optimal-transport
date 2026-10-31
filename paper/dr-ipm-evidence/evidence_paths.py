"""Locate the code directory of the repository (paper/PUBLIC links to ../code), or an explicitly selected one."""
from pathlib import Path
import os
HERE=Path(__file__).resolve().parent

def public_root():
    candidates=[]
    if os.environ.get('SIGNED_DIFFUSIVE_PUBLIC'):
        candidates.append(Path(os.environ['SIGNED_DIFFUSIVE_PUBLIC']).expanduser())
    candidates += [HERE.parent/'PUBLIC', HERE.parents[1]/'code']
    for path in candidates:
        if (path/'notebook').is_dir() and (path/'ipm_clarabel').is_dir():
            return path.resolve()
    raise FileNotFoundError('Run inside the repository (code/ beside paper/), or set SIGNED_DIFFUSIVE_PUBLIC.')
