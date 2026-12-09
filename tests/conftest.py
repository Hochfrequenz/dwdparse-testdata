import os
from pathlib import Path

import pytest

from . import testdata
from .srccheck import mismatches


SRC_HELP = (
    'Set DWDPARSE_SRC to a checkout of dwdparse (the directory that '
    'contains tests/data), e.g. '
    'DWDPARSE_SRC=../dwdparse uv run --no-sync pytest')


def dwdparse_src():
    """The dwdparse checkout under test, from ``DWDPARSE_SRC``."""
    value = os.environ.get('DWDPARSE_SRC')
    if not value:
        raise RuntimeError(f'DWDPARSE_SRC is not set. {SRC_HELP}')
    path = Path(value).resolve()
    if not (path / 'tests' / 'data').is_dir():
        raise RuntimeError(
            f'DWDPARSE_SRC={value} has no tests/data directory. '
            f'{SRC_HELP}')
    return path


@pytest.fixture(scope='session')
def src_dir():
    return dwdparse_src()


@pytest.fixture(scope='session')
def data_dir(src_dir):
    return src_dir / 'tests' / 'data'


@pytest.fixture(scope='session')
def testdata_file():
    manifest = testdata.load_manifest()
    entries = {e['filename']: e for e in manifest['files']}
    cache = testdata.cache_dir()

    def get(filename):
        if filename not in entries:
            raise KeyError(
                f'{filename} is not in the test data manifest')
        return testdata.fetch_file(
            entries[filename], manifest['base_url'], cache)

    return get


@pytest.fixture
def real_stations(testdata_file):
    with testdata.frozen_stations(testdata_file(testdata.STATION_LIST)):
        yield


def _abort_unless_installed_is_checkout():
    """End the whole session if the installed dwdparse is not DWDPARSE_SRC.

    Runs before any test, so no invocation can pass against a stale install.
    """
    value = os.environ.get('DWDPARSE_SRC')
    if not value:
        return  # tests that need the checkout error with SRC_HELP
    fix = (
        f'Install it with `uv pip install --no-deps {value}` and run '
        'again.')
    try:
        import dwdparse
    except ImportError:
        pytest.exit(
            f'dwdparse is not installed. {fix}', returncode=2)
    src_package = Path(value).resolve() / 'dwdparse'
    if not src_package.is_dir():
        pytest.exit(
            f'DWDPARSE_SRC={value} has no dwdparse package. {SRC_HELP}',
            returncode=2)
    problems = mismatches(src_package, Path(dwdparse.__file__).parent)
    if problems:
        pytest.exit(
            'The installed dwdparse is not the checkout in DWDPARSE_SRC '
            f'({value}): {"; ".join(problems)}. {fix}', returncode=2)


def pytest_configure(config):
    _abort_unless_installed_is_checkout()
    # Dirty mock so we don't download the station list on every test run
    from dwdparse.stations import _converter
    # Must contain all stations that we use in test data
    _converter.dwd_to_wmo = {
        'XXX': 'P0036',
        'YYY': '01049',
        '01766': '10315',
        '04911': '10788',
        '05484': 'M031',
    }
    _converter.wmo_to_dwd = dict(
        reversed(x) for x in _converter.dwd_to_wmo.items())
