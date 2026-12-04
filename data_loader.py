"""Strict atomic JSON import using only the standard library."""
import json
from dataclasses import fields
from pathlib import Path
from pcb_model import PCB

DEFAULT_DATA_PATH = Path(__file__).resolve().parent / "data" / "processes.json"


def _unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON field: {key}.")
        result[key] = value
    return result


def load_processes(manager, path=DEFAULT_DATA_PATH):
    """Return loaded PCBs. Any error leaves manager unchanged."""
    try:
        with Path(path).open(encoding="utf-8") as source:
            records = json.load(source, object_pairs_hook=_unique_keys)
    except OSError as exc:
        raise ValueError(f"Cannot read dataset {path}: {exc}") from exc
    except (ValueError, UnicodeError) as exc:
        raise ValueError(f"Invalid JSON in {path}: {exc}") from exc
    if not isinstance(records, list):
        raise ValueError("Dataset must be a JSON array of process objects.")
    required = {field.name for field in fields(PCB)}
    processes = []
    for index, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise ValueError(f"Record {index} must be an object.")
        if set(record) != required:
            raise ValueError(f"Record {index}: missing fields {sorted(required - record.keys())}; "
                             f"unknown fields {sorted(record.keys() - required)}.")
        try:
            processes.append(PCB(**record))
        except ValueError as exc:
            raise ValueError(f"Record {index}: {exc}") from exc
    return manager.add_processes(processes)
