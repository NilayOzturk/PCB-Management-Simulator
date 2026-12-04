"""Convert the preserved GitHub input; no scheduling or simulation behavior."""
import csv
import json
import re
from pathlib import Path
from pcb_model import PCB
from pcb_manager import PCBManager

ROOT = Path(__file__).resolve().parent
RAW_PATH = ROOT / "data" / "raw" / "input.txt"
OUTPUT_PATH = ROOT / "data" / "processes.json"


def convert_records(path=RAW_PATH):
    """Reject any invalid row; never skip or invent a source value."""
    processes = []
    with Path(path).open(encoding="utf-8", newline="") as source:
        for line, row in enumerate(csv.reader(source, strict=True), 1):
            if len(row) != 6:
                raise ValueError(f"Line {line}: expected six source columns.")
            name, arrival, priority, burst, ram, usage = [value.strip() for value in row]
            if not re.fullmatch(r"P[1-9][0-9]*", name):
                raise ValueError(f"Line {line}: invalid process identifier {name!r}.")
            values = (arrival, priority, burst, ram, usage)
            if not all(re.fullmatch(r"[0-9]+", value) for value in values):
                raise ValueError(f"Line {line}: source numeric fields must be nonnegative integers.")
            arrival, priority, burst, ram, usage = map(int, values)
            if not 0 <= priority <= 3:
                raise ValueError(f"Line {line}: source priority must be 0–3.")
            try:
                processes.append(PCB(int(name[1:]), name, "NEW", burst,
                                     priority + 1, arrival, burst))
            except ValueError as exc:
                raise ValueError(f"Line {line}: {exc}") from exc
    if len(processes) != 25:
        raise ValueError(f"Expected 25 source records, found {len(processes)}.")
    manager = PCBManager()
    manager.add_processes(processes)
    return [process.to_dict() for process in manager.display_processes()]


def main():
    records = convert_records()
    content = json.dumps(records, ensure_ascii=False, indent=2) + "\n"
    if OUTPUT_PATH.exists():
        if OUTPUT_PATH.read_text(encoding="utf-8") == content:
            print("Existing JSON already matches all 25 source records.")
            return
        raise FileExistsError("Output exists with different content; back it up before replacement.")
    with OUTPUT_PATH.open("x", encoding="utf-8", newline="\n") as output:
        output.write(content)
    print("Converted and validated 25 records.")


if __name__ == "__main__":
    main()
