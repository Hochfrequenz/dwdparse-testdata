from .srccheck import mismatches


def _package(root, files):
    root.mkdir()
    for name, text in files.items():
        (root / name).write_text(text)
    return root


def test_identical_packages_match(tmp_path):
    files = {'__init__.py': 'a = 1\n', 'units.py': 'b = 2\n'}
    src = _package(tmp_path / 'src', files)
    installed = _package(tmp_path / 'installed', files)
    assert mismatches(src, installed) == []


def test_changed_file_is_a_mismatch(tmp_path):
    src = _package(tmp_path / 'src', {'units.py': 'b = 2\n'})
    installed = _package(tmp_path / 'installed', {'units.py': 'b = 3\n'})
    assert mismatches(src, installed) == ['units.py differs']


def test_module_only_in_the_installed_copy_is_a_mismatch(tmp_path):
    src = _package(tmp_path / 'src', {'a.py': ''})
    installed = _package(tmp_path / 'installed', {'a.py': '', 'old.py': ''})
    assert mismatches(src, installed) == [
        'old.py is installed but not in the checkout']


def test_module_only_in_the_checkout_is_a_mismatch(tmp_path):
    src = _package(tmp_path / 'src', {'a.py': '', 'new.py': ''})
    installed = _package(tmp_path / 'installed', {'a.py': ''})
    assert mismatches(src, installed) == [
        'new.py is in the checkout but not installed']
