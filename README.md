# dwdparse-testdata

Frozen copies of files from the [DWD Open Data server](https://opendata.dwd.de/),
used as test fixtures for the snapshot tests of
[dwdparse](https://github.com/jdemaeyer/dwdparse).

DWD overwrites or removes most of its files within hours or days. Snapshot
tests need the same input on every run, so the inputs are frozen here.

## Source and licence of the data

**Source: Deutscher Wetterdienst**

All data files in this repository's releases were published by the
[Deutscher Wetterdienst (DWD)](https://www.dwd.de/) and are redistributed
under the [Creative Commons licence CC BY 4.0](https://creativecommons.org/licenses/by/4.0/),
as set out in the [DWD legal notice](https://www.dwd.de/copyright).

- Every file is a byte-for-byte copy of the file DWD published. Nothing has
  been altered, trimmed or re-packed. Only the file name of a release asset
  may differ from the original, because GitHub restricts asset names; the
  original name is recorded in the manifest.
- This includes the official weather warnings (CAP files), which are
  redistributed unchanged.
- The manifest of each release lists, per file, the original URL, the time
  it was retrieved and its SHA-256 checksum.
- The files are historical. They are test inputs, not current weather
  information, forecasts or warnings, and must not be used as such.
- DWD does not endorse this repository and gives no guarantee for the
  timeliness, accuracy or completeness of the data.

## How the files are used

The files are attached to [releases](../../releases) of this repository, not
committed to git. The dwdparse test suite downloads them by URL, verifies the
SHA-256 checksum it has pinned, and caches them.

Released files are never replaced. A changed or added file means a new
release tag.
