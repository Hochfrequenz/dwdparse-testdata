"""Download DWD files once and write a manifest for a test data release.

Usage: python -I tools/freeze.py <url-list> <outdir>

<url-list> holds one URL per line, optionally followed by whitespace and the
file name to store it under (default: the last segment of the URL path,
percent-decoded). Empty lines and lines starting with '#' are ignored.

<outdir> must be empty or not exist yet. Each file is stored there under its
original name, byte for byte as served, next to a `manifest.json` with, per
file: `asset` (release asset name), `filename` (original name),
`source_url`, `retrieved_at` (UTC), `sha256` and `size`.
"""
import datetime
import hashlib
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path
from typing import TypedDict


CHUNK_SIZE = 1024 * 1024
TIMEOUT = 120


class DownloadInfo(TypedDict):
    retrieved_at: str
    sha256: str
    size: int


class FileEntry(DownloadInfo):
    asset: str
    filename: str
    source_url: str


def asset_name(filename: str) -> str:
    return re.sub(r'[^A-Za-z0-9._-]', '.', filename)


def read_url_list(path: str | Path) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split()
            url = parts[0]
            if len(parts) > 2:
                raise ValueError(f'Unexpected line: {line!r}')
            if len(parts) == 2:
                filename = parts[1]
            else:
                path_part = urllib.parse.urlsplit(url).path
                filename = urllib.parse.unquote(path_part.rsplit('/', 1)[-1])
            entries.append((url, filename))
    return entries


def check_names(entries: list[tuple[str, str]]) -> None:
    filenames = [filename for _, filename in entries]
    assets = [asset_name(filename) for filename in filenames]
    for name in filenames:
        if not name or '/' in name or name in ('.', '..', 'manifest.json'):
            raise ValueError(f'Invalid file name: {name!r}')
    if len(set(filenames)) != len(filenames):
        raise ValueError('Duplicate file names in URL list')
    if len(set(assets)) != len(assets):
        raise ValueError('Two files map to the same asset name')


def download(url: str, target: Path) -> DownloadInfo:
    digest = hashlib.sha256()
    size = 0
    retrieved_at = datetime.datetime.now(datetime.timezone.utc)
    with urllib.request.urlopen(url, timeout=TIMEOUT) as response:
        expected = response.headers.get('Content-Length')
        with open(target, 'xb') as out:
            while chunk := response.read(CHUNK_SIZE):
                out.write(chunk)
                digest.update(chunk)
                size += len(chunk)
    if expected is not None and int(expected) != size:
        raise ValueError(
            f'{url}: expected {expected} bytes, got {size}')
    if size == 0:
        raise ValueError(f'{url}: empty file')
    return {
        'retrieved_at': retrieved_at.strftime('%Y-%m-%dT%H:%M:%SZ'),
        'sha256': digest.hexdigest(),
        'size': size,
    }


def main(url_list: str | Path, outdir: str | Path) -> None:
    entries = read_url_list(url_list)
    check_names(entries)
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    if any(outdir.iterdir()):
        raise SystemExit(f'{outdir} is not empty')
    files: list[FileEntry] = []
    for url, filename in entries:
        print(f'Downloading {url}', file=sys.stderr)
        info = download(url, outdir / filename)
        files.append({
            'asset': asset_name(filename),
            'filename': filename,
            'source_url': url,
            'retrieved_at': info['retrieved_at'],
            'sha256': info['sha256'],
            'size': info['size'],
        })
    with open(outdir / 'manifest.json', 'x', encoding='utf-8') as f:
        json.dump({'files': files}, f, indent=2)
        f.write('\n')
    total = sum(entry['size'] for entry in files)
    print(f'{len(files)} files, {total} bytes', file=sys.stderr)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
