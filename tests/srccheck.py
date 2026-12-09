"""Check that the installed dwdparse is the checkout under test."""
from pathlib import Path


def _modules(root):
    return {
        p.relative_to(root): p for p in root.rglob('*.py')
        if '__pycache__' not in p.parts
    }


def mismatches(src_package, installed_package):
    """Describe how two ``dwdparse`` package directories differ.

    Compares every ``*.py`` file in both directions; an empty list means
    the installed code is the code of the checkout.
    """
    src, installed = Path(src_package), Path(installed_package)
    ours, theirs = _modules(src), _modules(installed)
    problems = []
    for rel in sorted(ours.keys() | theirs.keys()):
        if rel not in theirs:
            problems.append(f'{rel} is in the checkout but not installed')
        elif rel not in ours:
            problems.append(f'{rel} is installed but not in the checkout')
        elif ours[rel].read_bytes() != theirs[rel].read_bytes():
            problems.append(f'{rel} differs')
    return problems
