import re
from pathlib import Path

import dwdparse


def _version(path):
    text = (path / 'dwdparse' / '__init__.py').read_text(encoding='utf-8')
    return re.search(r"^__version__ = ['\"]([^'\"]+)['\"]", text, re.M)[1]


def test_installed_dwdparse_is_the_checkout_under_test(src_dir):
    src = src_dir
    assert dwdparse.__version__ == _version(src), (
        'dwdparse is not installed from DWDPARSE_SRC; run '
        '`uv pip install --no-deps <DWDPARSE_SRC>`')
    # The version can stay the same between commits: compare the code too
    installed = Path(dwdparse.__file__).parent
    for path in sorted((src / 'dwdparse').rglob('*.py')):
        twin = installed / path.relative_to(src / 'dwdparse')
        assert twin.is_file() and twin.read_bytes() == path.read_bytes(), (
            f'{twin} differs from {path}; reinstall with '
            '`uv pip install --no-deps <DWDPARSE_SRC>`')
