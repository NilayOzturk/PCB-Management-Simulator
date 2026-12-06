
"""FIFO CPU process simulation engine."""

from core.ready_queue import ReadyQueue
from core.process_state import transition_process


class SimulationEngine:

    def __init__(self, manager):
        self.manager = manager
        self.ready_queue = ReadyQueue()

        self.execution_order = []
        self.state_history = []
        self.completed_count = 0
        self.current_time = 0

    def _change_state(self, pid, new_state):
        process = self.manager.search_process(pid)
        old_state = process.state

        updated = transition_process(
            self.manager,
            pid,
            new_state
        )

        self.state_history.append({
            "pid": pid,
            "process_name": updated.process_name,
            "from": old_state,
            "to": new_state,
            "time": self.current_time
        })

        return updated

    def run(self):
        """Run all NEW and READY processes using FIFO scheduling."""

        self.ready_queue.clear()
        self.execution_order = []
        self.state_history = []
        self.completed_count = 0
        self.current_time = 0

        processes = self.manager.display_processes()

        if any(p.state == "RUNNING" for p in processes):
            raise ValueError(
                "Simulation cannot start with a RUNNING process."
            )

        pending = sorted(
            [p for p in processes if p.state in {"NEW", "READY"}],
            key=lambda p: (p.arrival_time, p.pid)
        )

        index = 0

        while index < len(pending) or not self.ready_queue.is_empty():

            while (
                index < len(pending)
                and pending[index].arrival_time <= self.current_time
            ):
                process = pending[index]

                if process.state == "NEW":
                    self._change_state(process.pid, "READY")

                self.ready_queue.enqueue(process.pid)
                index += 1

            if self.ready_queue.is_empty():
                self.current_time = pending[index].arrival_time
                continue

            pid = self.ready_queue.dequeue()

            process = self._change_state(pid, "RUNNING")

            self.execution_order.append(pid)

            execution_time = process.remaining_time

            self.manager.update_process(
                pid,
                remaining_time=0
            )

            self.current_time += execution_time

            self._change_state(pid, "TERMINATED")

            self.completed_count += 1

        return {
            "completed_count": self.completed_count,
            "execution_order": self.execution_order.copy(),
            "total_cpu_time": self.current_time,
            "state_history": self.state_history.copy()
        }
