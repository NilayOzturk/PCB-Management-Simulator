"""In-memory PCB CRUD, independent of scheduling and presentation."""
from dataclasses import fields, replace
from types import MappingProxyType
from pcb_model import PCB, validate_pid


class PCBManager:
    def __init__(self):
        self._processes = {}

    @property
    def processes(self):
        """Read-only live mapping; compatible with len(manager.processes)."""
        return MappingProxyType(self._processes)

    def add_process(self, process):
        self.add_processes([process])
        return process

    def add_processes(self, processes):
        """Validate the entire batch before committing; never overwrite."""
        pending = {}
        for process in processes:
            if not isinstance(process, PCB):
                raise ValueError("Each process must be a PCB object.")
            process.__post_init__()
            if process.pid in self._processes or process.pid in pending:
                raise ValueError(f"Duplicate pid: {process.pid}.")
            pending[process.pid] = process
        self._processes.update(pending)
        return list(pending.values())

    def search_process(self, pid):
        validate_pid(pid)
        return self._processes.get(pid)

    def _require(self, pid):
        process = self.search_process(pid)
        if process is None:
            raise KeyError(f"Process with pid {pid} does not exist.")
        return process

    def remove_process(self, pid):
        self._require(pid)
        return self._processes.pop(pid)

    def update_process(self, pid, **changes):
        """Replace a validated snapshot. PID cannot change; no transition policy."""
        current = self._require(pid)
        allowed = {field.name for field in fields(PCB)} - {"pid"}
        invalid = changes.keys() - allowed
        if invalid:
            raise ValueError(f"Fields cannot be updated: {', '.join(sorted(invalid))}.")
        updated = replace(current, **changes)
        self._processes[pid] = updated
        return updated

    def display_processes(self):
        """Return a new list in insertion order; caller controls rendering."""
        return list(self._processes.values())
