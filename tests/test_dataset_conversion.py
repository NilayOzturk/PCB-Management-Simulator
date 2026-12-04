import csv
import json
import tempfile
import unittest
from pathlib import Path
from convert_dataset import RAW_PATH, OUTPUT_PATH, convert_records
from pcb_model import PCB
from pcb_manager import PCBManager
from data_loader import load_processes


class DatasetConversionTests(unittest.TestCase):
    def test_all_source_fields_mapped(self):
        converted = convert_records()
        with RAW_PATH.open(encoding="utf-8", newline="") as source:
            original = list(csv.reader(source))
        self.assertEqual(len(original), 25)
        self.assertEqual(len(converted), 25)
        self.assertEqual({r["pid"] for r in converted}, set(range(1, 26)))
        for row, record in zip(original, converted):
            name, arrival, priority, burst, ram, usage = [v.strip() for v in row]
            with self.subTest(process=name):
                self.assertEqual(record, dict(pid=int(name[1:]), process_name=name,
                    state="NEW", cpu_burst_time=int(burst), priority=int(priority)+1,
                    arrival_time=int(arrival), remaining_time=int(burst)))
                PCB(**record)
        with OUTPUT_PATH.open(encoding="utf-8") as source:
            self.assertEqual(json.load(source), converted)
        manager = PCBManager()
        self.assertEqual([p.to_dict() for p in load_processes(manager)], converted)

    def test_conversion_preserves_raw(self):
        before = RAW_PATH.read_bytes()
        convert_records()
        self.assertEqual(RAW_PATH.read_bytes(), before)

    def test_invalid_source_rejected(self):
        original = RAW_PATH.read_text(encoding="utf-8").splitlines()
        for replacement in ("P1,0,1,0,574,4", "P1,0,4,2,574,4",
                            "P1,-1,1,2,574,4", "X1,0,1,2,574,4",
                            "P1,0,1,2,574", original[1], ""):
            with self.subTest(row=replacement), tempfile.TemporaryDirectory() as folder:
                path = Path(folder)/"bad.txt"
                path.write_text("\n".join([replacement]+original[1:]), encoding="utf-8")
                with self.assertRaises(ValueError):
                    convert_records(path)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"short.txt"
            path.write_text("\n".join(original[:-1]), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Expected 25"):
                convert_records(path)

    def test_priority_order_preserved(self):
        records = convert_records()
        for left in records:
            for right in records:
                self.assertEqual(left["priority"] < right["priority"],
                                 left["priority"]-1 < right["priority"]-1)
