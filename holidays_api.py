# holidays_api.py
# External data for the ST5 question: "Which queues have SLA deadlines that
# fall on Brazilian national holidays?" The ticket exports have no calendar
# information, so the national holidays come from BrasilAPI.
#
#   Provider:  BrasilAPI (https://brasilapi.com.br), open-source, MIT license
#   Endpoint:  GET https://brasilapi.com.br/api/feriados/v1/{year}
#   Parameter: year (path parameter, 4 digits), one request per year needed
#   Response:  a JSON list; each item is a dictionary with the keys
#              "date" (text, YYYY-MM-DD), "name" (text) and "type" (text,
#              for example "national"). Other keys (e.g. "full_name") are ignored.
#
# Source modes (--source):
#   live   request the API; any failure stops the run
#   cache  use the response saved by an earlier live run (data/external/)
#   auto   try live; if the request or its checks fail, use the saved
#          response and record that a fallback happened
#
# A response is saved to the cache only AFTER it passes every check, so an
# unsuitable response can never replace a good saved one.
#
# AI disclosure (PUCPR Resolution 274/2024): During the preparation of this code,
# the author(s) used Claude (Anthropic, model claude-opus-5-5) to write the API
# request, error handling, response checks, caching and DataFrame conversion
# (AI log Entry 035). After using this tool, the author(s) reviewed and edited
# the content as needed and take full responsibility for the content.

import hashlib
import json
from datetime import datetime

import pandas as pd
import requests

from batch_io import PROJECT_DIR

PROVIDER = "BrasilAPI (https://brasilapi.com.br) - open-source project, MIT license"
ENDPOINT = "https://brasilapi.com.br/api/feriados/v1/{year}"
TIMEOUT_SECONDS = 10
EXTERNAL_DIR = PROJECT_DIR / "data" / "external"

SOURCE_LIVE = "live"
SOURCE_CACHE = "cache"
SOURCE_AUTO = "auto"
SOURCE_CHOICES = (SOURCE_AUTO, SOURCE_LIVE, SOURCE_CACHE)

# The JSON keys the pipeline needs, and the DataFrame column each one becomes.
REQUIRED_KEYS = {"date": "holiday_date", "name": "holiday_name", "type": "holiday_type"}

UNITS = ("holiday_date: one calendar day, ISO 8601 text YYYY-MM-DD, no time and no "
         "time zone (a holiday covers the whole local day); holiday_name and "
         "holiday_type: text in Portuguese as published by the provider. Scope: "
         "Brazilian NATIONAL holidays only (no state or municipal holidays).")

USE_CONDITIONS = ("Free public API, no key or registration. Open-source project under "
                  "the MIT license (https://github.com/BrasilAPI/BrasilAPI). No published "
                  "rate limit or availability guarantee: the pipeline makes one request "
                  "per year per run and keeps a saved copy so it can run offline.")


def cache_paths(year):
    """Return the paths of the saved response and its metadata for one year."""
    return (EXTERNAL_DIR / f"holidays_BR_{year}.json",
            EXTERNAL_DIR / f"holidays_BR_{year}_meta.json")


def fetch_holidays(year):
    """Send one controlled GET request and return (holidays, metadata).

    Raises ValueError with a clear message for a timeout, a network error,
    an HTTP error status or a response that is not JSON.
    """
    url = ENDPOINT.format(year=year)
    try:
        response = requests.get(url, timeout=TIMEOUT_SECONDS,
                                headers={"Accept": "application/json",
                                         "User-Agent": "NexoTech-triage-course-project"})
        response.raise_for_status()
        holidays = response.json()
    except requests.exceptions.Timeout:
        raise ValueError(f"BrasilAPI did not answer within {TIMEOUT_SECONDS} s ({url})")
    except requests.exceptions.HTTPError as error:
        raise ValueError(f"BrasilAPI returned HTTP {error.response.status_code} for {url}")
    except requests.exceptions.JSONDecodeError:
        # Checked before RequestException, because this error is also one
        raise ValueError(f"BrasilAPI answered {url} with something that is not JSON")
    except requests.exceptions.RequestException as error:
        raise ValueError(f"could not reach BrasilAPI ({type(error).__name__}): {url}")

    metadata = {
        "provider": PROVIDER,
        "endpoint": ENDPOINT,
        "url": url,
        "method": "GET",
        "parameters": {"year": year},
        "timeout_seconds": TIMEOUT_SECONDS,
        "http_status": response.status_code,
        "acquired_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "response_sha256": hashlib.sha256(response.content).hexdigest(),
        "records": len(holidays) if isinstance(holidays, list) else None,
        "json_structure": "list of dictionaries with keys date, name, type",
        "units": UNITS,
        "use_conditions": USE_CONDITIONS,
    }
    return holidays, metadata


def check_json_structure(holidays, year):
    """Check the raw JSON: a non-empty list of dictionaries with the required keys."""
    if not isinstance(holidays, list):
        raise ValueError(f"holiday data for {year} is not a list (got {type(holidays).__name__})")
    if len(holidays) == 0:
        raise ValueError(f"holiday data for {year} is empty")
    for position, item in enumerate(holidays):
        if not isinstance(item, dict):
            raise ValueError(f"holiday item {position} for {year} is not a dictionary")
        missing = [key for key in REQUIRED_KEYS if key not in item]
        if missing:
            raise ValueError(f"holiday item {position} for {year} has no {missing}")


def holidays_to_frame(holidays, year):
    """Convert the list of holiday dictionaries into a DataFrame with clear names."""
    frame = pd.DataFrame([{column: item[key] for key, column in REQUIRED_KEYS.items()}
                          for item in holidays])
    frame["holiday_date"] = pd.to_datetime(frame["holiday_date"], format="%Y-%m-%d",
                                           errors="coerce")
    frame["holiday_name"] = frame["holiday_name"].astype(str).str.strip()
    frame["holiday_type"] = frame["holiday_type"].astype(str).str.strip()
    frame["holiday_year"] = year
    return frame


def check_holiday_frame(frame, year):
    """Check types, coverage and uniqueness of one year's holidays.

    Returns a list of (check, result) pairs. Raises ValueError if the data
    cannot be trusted for the join, which stops the run (or, in auto mode,
    triggers the fallback to the saved copy).
    """
    if frame["holiday_date"].isna().any():
        raise ValueError(f"some holiday dates for {year} are not valid YYYY-MM-DD dates")
    if not pd.api.types.is_datetime64_any_dtype(frame["holiday_date"]):
        raise ValueError("holiday_date is not a date column")
    outside = frame[frame["holiday_date"].dt.year != year]
    if len(outside) > 0:
        raise ValueError(f"{len(outside)} holiday(s) in the {year} response are outside {year}")
    if (frame["holiday_name"] == "").any():
        raise ValueError(f"a holiday for {year} has no name")
    duplicated = frame[frame["holiday_date"].duplicated(keep=False)]
    if len(duplicated) > 0:
        raise ValueError(f"holiday dates repeat in the {year} response: "
                         f"{sorted(duplicated['holiday_date'].dt.strftime('%Y-%m-%d').unique())}")
    return [
        (f"{year}: structure", "list of dictionaries with date, name, type"),
        (f"{year}: date type", "all dates valid (datetime64)"),
        (f"{year}: coverage", f"{len(frame)} holidays, all inside {year}, "
                              f"{frame['holiday_date'].min():%Y-%m-%d} to "
                              f"{frame['holiday_date'].max():%Y-%m-%d}"),
        (f"{year}: uniqueness", "one row per date"),
    ]


def save_to_cache(holidays, metadata, year):
    """Save the checked response and its metadata, replacing an older copy safely."""
    EXTERNAL_DIR.mkdir(parents=True, exist_ok=True)
    data_path, meta_path = cache_paths(year)
    for path, content in ((data_path, holidays), (meta_path, metadata)):
        temporary = path.with_suffix(".tmp")
        temporary.write_text(json.dumps(content, ensure_ascii=False, indent=2), encoding="utf-8")
        temporary.replace(path)
    return data_path, meta_path


def load_from_cache(year):
    """Return (holidays, metadata) saved by an earlier live run, or raise ValueError."""
    data_path, meta_path = cache_paths(year)
    if not data_path.exists() or not meta_path.exists():
        raise ValueError(f"no saved holiday data for {year} in data/external/ "
                         f"(run once with --source live while online)")
    holidays = json.loads(data_path.read_text(encoding="utf-8"))
    metadata = json.loads(meta_path.read_text(encoding="utf-8"))
    return holidays, metadata


def get_year_live(year):
    """Request, check and save one year; return (frame, metadata, checks)."""
    holidays, metadata = fetch_holidays(year)
    check_json_structure(holidays, year)
    frame = holidays_to_frame(holidays, year)
    checks = check_holiday_frame(frame, year)
    save_to_cache(holidays, metadata, year)
    return frame, metadata, checks


def get_year_cached(year):
    """Load and check one saved year; return (frame, metadata, checks)."""
    holidays, metadata = load_from_cache(year)
    check_json_structure(holidays, year)
    frame = holidays_to_frame(holidays, year)
    checks = check_holiday_frame(frame, year)
    return frame, metadata, checks


def acquire_holidays(years, source, logger):
    """Return (holidays, source_mode, metadata_list, checks) for the given years.

    source_mode is "live", "cache" or "cache (fallback: <reason>)".
    """
    frames, metadata_list, checks = [], [], []
    modes = []
    for year in years:
        if source == SOURCE_CACHE:
            frame, metadata, year_checks = get_year_cached(year)
            modes.append(SOURCE_CACHE)
        elif source == SOURCE_LIVE:
            frame, metadata, year_checks = get_year_live(year)
            modes.append(SOURCE_LIVE)
        else:
            try:
                frame, metadata, year_checks = get_year_live(year)
                modes.append(SOURCE_LIVE)
            except ValueError as error:
                logger.warning(f"  live request for {year} failed: {error}")
                logger.warning(f"  falling back to the saved copy for {year}")
                frame, metadata, year_checks = get_year_cached(year)
                modes.append(f"cache (fallback: live failed - {error})")
        logger.info(f"  {year}: {len(frame)} holidays, mode {modes[-1]}, "
                    f"acquired {metadata['acquired_at']}")
        frames.append(frame)
        metadata_list.append(metadata)
        checks.extend(year_checks)

    holidays = pd.concat(frames, ignore_index=True)
    source_mode = modes[0] if len(set(modes)) == 1 else "; ".join(modes)
    return holidays, source_mode, metadata_list, checks
