import json
import tempfile
import unittest
from dataclasses import FrozenInstanceError
from pathlib import Path
from pcb_model import PCB, STATES
from pcb_manager import PCBManager
from data_loader import load_processes


def pcb(**changes):
    values = dict(pid=101, process_name="Chrome", state="NEW", cpu_burst_time=8,
                  priority=2, arrival_time=0, remaining_time=8)
    values.update(changes)
    return PCB(**values)


class PCBTests(unittest.TestCase):
    def setUp(self):
        self.manager = PCBManager()
        self.process = pcb()

    def test_add(self):
        self.assertIs(self.manager.add_process(self.process), self.process)
        self.assertIs(self.manager.processes[101], self.process)

    def test_remove(self):
        self.manager.add_process(self.process)
        self.assertEqual(self.manager.remove_process(101), self.process)
        self.assertIsNone(self.manager.search_process(101))
        self.assertEqual(self.process.state, "NEW")

    def test_update(self):
        self.manager.add_process(self.process)
        updated = self.manager.update_process(101, process_name="Browser", priority=5,
                                              cpu_burst_time=10, arrival_time=1,
                                              state="READY", remaining_time=7)
        self.assertEqual(updated.to_dict(), pcb(process_name="Browser", priority=5,
                         cpu_burst_time=10, arrival_time=1, state="READY", remaining_time=7).to_dict())
        self.assertEqual(self.process.state, "NEW")

    def test_search_existing(self):
        self.manager.add_process(self.process)
        self.assertIs(self.manager.search_process(101), self.process)

    def test_search_missing(self):
        self.assertIsNone(self.manager.search_process(999))

    def test_list(self):
        self.assertEqual(self.manager.display_processes(), [])
        self.manager.add_process(self.process)
        self.manager.add_process(pcb(pid=102))
        result = self.manager.display_processes()
        self.assertEqual([p.pid for p in result], [101, 102])
        result.clear()
        self.assertEqual(len(self.manager.processes), 2)

    def test_duplicate(self):
        self.manager.add_process(self.process)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.manager.add_process(pcb(process_name="Other"))
        self.assertIs(self.manager.search_process(101), self.process)

    def test_invalid_fields(self):
        invalid = dict(pid=[0, -1, True, 1.5, "101", None],
                       process_name=["", "  ", None, 42],
                       state=["INVALID", "new", [], None],
                       cpu_burst_time=[-1, 0, True, 1.5, "8", None],
                       priority=[0, 6, -1, True, 2.5, "2", None],
                       arrival_time=[-1, True, 0.5, "0", None],
                       remaining_time=[-1, 9, True, 1.5, "8", None])
        for field, values in invalid.items():
            for value in values:
                with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                    pcb(**{field: value})

    def test_valid_boundaries_and_states(self):
        for state in STATES:
            self.assertEqual(pcb(state=state, remaining_time=0).state, state)
        self.assertEqual(pcb(priority=1).priority, 1)
        self.assertEqual(pcb(priority=5).priority, 5)

    def test_invalid_update_atomic(self):
        self.manager.add_process(self.process)
        for changes in ({"priority": 9}, {"cpu_burst_time": 2}, {"unknown": 1}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.manager.update_process(101, **changes)
            self.assertIs(self.manager.search_process(101), self.process)
        with self.assertRaises(TypeError):
            self.manager.update_process(101, pid=102)

    def test_nonexistent_update_delete(self):
        for method in (self.manager.update_process, self.manager.remove_process):
            with self.assertRaises(KeyError):
                method(101)

    def test_invalid_lookup_identifiers(self):
        for method in (self.manager.search_process, self.manager.remove_process,
                       self.manager.update_process):
            for value in (True, 0, "101", None):
                with self.subTest(value=value), self.assertRaises(ValueError):
                    method(value)

    def test_storage_protected(self):
        self.manager.add_process(self.process)
        with self.assertRaises(TypeError):
            self.manager.processes[102] = self.process
        with self.assertRaises(FrozenInstanceError):
            self.process.pid = 102
        with self.assertRaises(ValueError):
            self.manager.add_process({"pid": 102})

    def test_batch_atomic(self):
        with self.assertRaises(ValueError):
            self.manager.add_processes([self.process, pcb()])
        self.assertEqual(self.manager.display_processes(), [])

    def test_dataset_and_reload(self):
        loaded = load_processes(self.manager)
        self.assertEqual(len(loaded), 25)
        self.assertEqual(len({p.pid for p in loaded}), 25)
        with self.assertRaises(ValueError):
            load_processes(self.manager)
        self.assertEqual(self.manager.display_processes(), loaded)
        other = PCBManager()
        self.assertEqual(load_processes(other), loaded)

    def test_json_failures_atomic(self):
        valid = self.process.to_dict()
        missing = dict(valid); missing.pop("state")
        extra = dict(valid, unexpected=1)
        invalid = dict(valid, priority=9)
        cases = ["{", "{}", "null", '[1]', json.dumps([missing]),
                 json.dumps([extra]), json.dumps([valid, invalid]),
                 json.dumps([valid, valid]), '[{"pid":101,"pid":102}]']
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"input.json"
            self.manager.add_process(pcb(pid=999))
            before = self.manager.display_processes()
            for content in cases:
                path.write_text(content, encoding="utf-8")
                with self.subTest(content=content), self.assertRaises(ValueError):
                    load_processes(self.manager, path)
                self.assertEqual(self.manager.display_processes(), before)
            path.write_bytes(bytes([255]))
            with self.assertRaises(ValueError):
                load_processes(self.manager, path)
            path.unlink()
            with self.assertRaisesRegex(ValueError, "Cannot read"):
                load_processes(self.manager, path)

    def test_json_collision_atomic(self):
        self.manager.add_process(pcb(pid=25))
        with self.assertRaises(ValueError):
            load_processes(self.manager)
        self.assertEqual(len(self.manager.processes), 1)

    def test_empty_dataset(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"empty.json"
            path.write_text("[]", encoding="utf-8")
            self.assertEqual(load_processes(self.manager, path), [])

    def test_missing_constructor_field(self):
        values = self.process.to_dict(); values.pop("state")
        with self.assertRaises(TypeError):
            PCB(**values)


if __name__ == "__main__":
    unittest.main()
