# dwdparse-testdata

Frozen copies of files from the [DWD Open Data server](https://opendata.dwd.de/),
used as test fixtures for the snapshot tests of
[dwdparse](https://github.com/jdemaeyer/dwdparse). The snapshot tests
themselves are in this repository too, see
[Safety net for dwdparse](#safety-net-for-dwdparse).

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
committed to git. The safety net below downloads them by URL, verifies the
SHA-256 checksum from the manifest of the release, and caches them.

Released files are never replaced. A changed or added file means a new
release tag.

## Versioning

Release tags follow [Semantic Versioning](https://semver.org/) (`vMAJOR.MINOR.PATCH`),
read from the point of view of a test suite that pins the files of a release:

- **MAJOR**: a file of the previous release is missing or has different
  content. Snapshots built on it have to be regenerated.
- **MINOR**: files were added; every file of the previous release is still
  there, byte for byte.
- **PATCH**: the files are identical; only the manifest's metadata or the
  release notes were corrected.

Snapshots and tests are not part of the data version; a release tag versions
the files only.

## Files in release v1.0.0

Original URL, retrieval time and checksum of each file. The same data is in
[`releases/v1.0.0/manifest.json`](releases/v1.0.0/manifest.json).

| File | Original URL | Retrieved at (UTC) | Size (bytes) | SHA-256 |
|---|---|---|---|---|
| `MOSMIX_L_2026120909.kmz` | <https://opendata.dwd.de/weather/local_forecasts/mos/MOSMIX_L/all_stations/kml/MOSMIX_L_2026120909.kmz> | 2026-12-09T13:42:37Z | 85143874 | `1984ad42e1c8618cd6bf47d2763aed7af8c4c7967fab2a1df5e6d34d3b785d82` |
| `MOSMIX_S_2026120913_240.kmz` | <https://opendata.dwd.de/weather/local_forecasts/mos/MOSMIX_S/all_stations/kml/MOSMIX_S_2026120913_240.kmz> | 2026-12-09T13:42:38Z | 36056243 | `4ff0a02ead1b5925a2c72578b13b69b435d748b9cd33f474d91754b57b23738e` |
| `Z__C_EDZW_20261209130000_bda01,synop_bufr_GER_999999_999999__MW_741.json.bz2` | <https://opendata.dwd.de/weather/weather_reports/synoptic/germany/json/Z__C_EDZW_20261209130000_bda01%2Csynop_bufr_GER_999999_999999__MW_741.json.bz2> | 2026-12-09T13:42:38Z | 712191 | `7d25daea795a574f2e0918c943b7d14f84a355c83ad9a4b92870fe6d775f0c22` |
| `composite_rv_20261209_1335.tar` | <https://opendata.dwd.de/weather/radar/composite/rv/composite_rv_20261209_1335.tar> | 2026-12-09T13:42:39Z | 12421120 | `a23c4782716080fb29ed0f5a5429b5d845dcee28729d41145d7f0145f2983e7a` |
| `Z_CAP_C_EDZW_20261209133906_PVW_STATUS_PREMIUMDWD_COMMUNEUNION_MUL.zip` | <https://opendata.dwd.de/weather/alerts/cap/COMMUNEUNION_DWD_STAT/Z_CAP_C_EDZW_20261209133906_PVW_STATUS_PREMIUMDWD_COMMUNEUNION_MUL.zip> | 2026-12-09T13:42:39Z | 2077682 | `ccc9d7ef98db5539da57128777243fd8993f9426e632bc1ffe44a156c9c3b836` |
| `10315-BEOB.csv` | <https://opendata.dwd.de/weather/weather_reports/poi/10315-BEOB.csv> | 2026-12-09T13:42:39Z | 7203 | `c76210b1eea35860f0171a5d2c531109109d3bcfda901fcc79eab61390029b90` |
| `10788-BEOB.csv` | <https://opendata.dwd.de/weather/weather_reports/poi/10788-BEOB.csv> | 2026-12-09T13:42:39Z | 7208 | `f6d86c3dd3498e2aacfc625553973d662d34de4eccf4dc4af5bb2a699822cd02` |
| `A191_-BEOB.csv` | <https://opendata.dwd.de/weather/weather_reports/poi/A191_-BEOB.csv> | 2026-12-09T13:42:40Z | 7409 | `9394707d2187918e751b1c604a7dc396e7d4267a263e6f734da1e121c3be998d` |
| `A226_-BEOB.csv` | <https://opendata.dwd.de/weather/weather_reports/poi/A226_-BEOB.csv> | 2026-12-09T13:54:05Z | 7339 | `c4bd582ff8705a47d67452d2a4cb32a68a97e9c0afc62332cd17d70a42412272` |
| `stundenwerte_FF_01766_19820101_20251231_hist.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/wind/historical/stundenwerte_FF_01766_19820101_20251231_hist.zip> | 2026-12-09T13:42:40Z | 1827393 | `c39ee37557f4a4fb7df790a7ac03f5aae9e55eb72a1237ddd971266eb1099aac` |
| `stundenwerte_N_01766_19891001_20251231_hist.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/cloudiness/historical/stundenwerte_N_01766_19891001_20251231_hist.zip> | 2026-12-09T13:42:40Z | 980591 | `2980af627e8387f30595935bb51bc5945cb69b8994bfe1e941917fbc1bd446ef` |
| `stundenwerte_P0_01766_19891001_20251231_hist.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/pressure/historical/stundenwerte_P0_01766_19891001_20251231_hist.zip> | 2026-12-09T13:42:40Z | 1798752 | `783884ef48dd48100a8f381fea1b9ed892e8db59512c476175d8caabfef9139a` |
| `stundenwerte_RR_01766_19950901_20251231_hist.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/precipitation/historical/stundenwerte_RR_01766_19950901_20251231_hist.zip> | 2026-12-09T13:42:41Z | 795586 | `2e667919d0ddb9a6411f7a2bfa75e17437be234c20ea16925b042e85d6bd9cf6` |
| `stundenwerte_SD_01766_19891001_20250223_hist.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/sun/historical/stundenwerte_SD_01766_19891001_20250223_hist.zip> | 2026-12-09T13:42:41Z | 749372 | `08ae6cda8c2c70017c85678cf0ef69aa96101b92da9c1461064a36a2f56814f8` |
| `stundenwerte_TD_01766_19891001_20251231_hist.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/dew_point/historical/stundenwerte_TD_01766_19891001_20251231_hist.zip> | 2026-12-09T13:42:41Z | 1850893 | `92f1455b175f1557b951513bbfcbe624edfde1690f2460a09526843adf2d60d7` |
| `stundenwerte_TU_01766_19891001_20251231_hist.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/air_temperature/historical/stundenwerte_TU_01766_19891001_20251231_hist.zip> | 2026-12-09T13:42:42Z | 1725210 | `ac56de3d29e88648f4dfe14fd1314ee565d65a0ac75ad3d8350f88c2ee6dcf32` |
| `stundenwerte_VV_01766_19891001_20251231_hist.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/visibility/historical/stundenwerte_VV_01766_19891001_20251231_hist.zip> | 2026-12-09T13:42:42Z | 1097476 | `4d159ef740d69b34d6e6454eb6b02dbc61f4d12bcd0c2af8cdce9e9230d6eb3b` |
| `10minutenwerte_extrema_wind_01766_akt.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/extreme_wind/recent/10minutenwerte_extrema_wind_01766_akt.zip> | 2026-12-09T13:42:42Z | 588887 | `91345994aff810a157876ab9ee533e5ded454b61f7f0bce8ea1e7a148a90632b` |
| `Meta_Daten_zehn_min_fx_01766.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/extreme_wind/meta_data/Meta_Daten_zehn_min_fx_01766.zip> | 2026-12-09T13:42:43Z | 9633 | `5ce3ce7c9a0f8751d134c54ae451e4a7bf1642d29c0ba609ea1cfa4e416d5159` |
| `10minutenwerte_SOLAR_04911_akt.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/solar/recent/10minutenwerte_SOLAR_04911_akt.zip> | 2026-12-09T13:42:43Z | 91385 | `70af28a514faa18f973293277d1c13e1f0af770632340f4ec6faf2a4b51bb891` |
| `Meta_Daten_zehn_min_sd_04911.zip` | <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/solar/meta_data/Meta_Daten_zehn_min_sd_04911.zip> | 2026-12-09T13:42:43Z | 4526 | `88c8a3f1aa479901a4ae2ba18cbab6bac05d3e8436dbd8869f7c0190b13074af` |
| `station_list.html` | <https://www.dwd.de/DE/leistungen/klimadatendeutschland/statliste/statlex_html.html?view=nasPublication> | 2026-12-09T13:42:43Z | 5880529 | `4926bda03db77d16e0aab986cb105ad13fb5dde2ee00b578e79961e98fcd5af8` |

The release asset of `Z__C_EDZW_20261209130000_bda01,synop_bufr_GER_999999_999999__MW_741.json.bz2` is named `Z__C_EDZW_20261209130000_bda01.synop_bufr_GER_999999_999999__MW_741.json.bz2`.

## Safety net for dwdparse

Snapshot tests that pin everything the parsers of
[dwdparse](https://github.com/jdemaeyer/dwdparse) emit, so that a change in
parser output is noticed. They run against any dwdparse checkout; no code of
dwdparse is copied here. The snapshots of the small fixtures do contain the
parsed content of dwdparse's own DWD fixtures (`tests/data`), including the
text of the official warnings in those fixtures. Only the digest of the large
CAP file stores warning text as hashes.

What is checked:

- Small fixtures (`tests/data` of the dwdparse checkout): the full output of
  each parser is compared with a snapshot. Radar grids are summarised (shape,
  value range, hash).
- The 22 large files of release `v1.0.0` (about 154 MB, downloaded once,
  verified against `releases/v1.0.0/manifest.json` and cached in
  `.cache/testdata/`): the snapshot holds a digest per file, namely record
  count, one hash over all records, a per-field summary and the first and last
  records. These tests use the frozen DWD station list instead of the
  five-station mock.
- Coverage guards: every parser class needs a small and a large case (or a
  stated exemption), every frozen file must be used, and the installed
  `dwdparse` must be the checkout under test.

### Run it locally

    git clone https://github.com/jdemaeyer/dwdparse ../dwdparse
    uv sync
    uv pip install --no-deps ../dwdparse
    DWDPARSE_SRC=../dwdparse uv run --no-sync pytest

`DWDPARSE_SRC` is required; without it the tests fail with an error that says
so. Run `uv pip install --no-deps ../dwdparse` again after every change in
the checkout, as the tests check that the installed code is the code in
`DWDPARSE_SRC`. Add `-m "not large"` for the quick run without the large
files (the tests marked `large` are the ones that need them). Set
`DWDPARSE_TESTDATA_DIR` to cache the large files somewhere else. A missing or
corrupt file makes the tests fail; they are never skipped.

### Check a branch or fork before a pull request

Run the workflow "Check dwdparse output" by hand (Actions tab, "Run
workflow") and enter `repository` (for example `yourname/dwdparse`) and `ref`
(a branch, tag or commit). The summary of the run names the repository, ref
and commit that were tested.

### A red scheduled run

The workflow also runs every Monday and on every pull request here, against
`master` of `jdemaeyer/dwdparse`. A red run means the parser output of
dwdparse differs from the snapshots (or a file could not be downloaded). Look
at the diff in the log. If the change is a bug, report it to dwdparse. If it
is intended, update the snapshots as described next.

### Update snapshots after an intended output change

Run the tests with `--snapshot-update` against the changed dwdparse checkout:

    DWDPARSE_SRC=../dwdparse uv run --no-sync pytest --snapshot-update

Review the diff of `tests/__snapshots__/` and open a pull request here.

### Adding or replacing a frozen file

Released files are never replaced. Download the new file set with
`tools/freeze.py`, publish it as a new release tag, then change `RELEASE` in
`tests/testdata.py`, the large cases in `tests/test_snapshots.py`, and
regenerate the snapshots.

### Attribution of the snapshots

For the snapshots in `tests/__snapshots__/`:
Based on data from Deutscher Wetterdienst, parsed and summarised.
In the large-file digests, the free-text fields of the official warnings
(headline, description, instruction) appear only as hashes.
