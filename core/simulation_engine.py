"""CPU process simulation engine supporting FCFS and non-preemptive SJF."""

from core.ready_queue import ReadyQueue
from core.process_state import transition_process


class SimulationEngine:

    def __init__(self, manager):
        self.manager = manager
        self.ready_queue = ReadyQueue()

        self.execution_order = []
        self.state_history = []
        self.timeline = []
        self.metrics = {}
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

    def _pick_next_pid(self, algorithm, arrived_pids):
        if algorithm == "FCFS":
            return self.ready_queue.dequeue()

        if algorithm == "SJF":
            candidates = []
            for pid in arrived_pids:
                proc = self.manager.search_process(pid)
                if proc is not None and proc.state == "READY":
                    candidates.append(proc)

            if not candidates:
                return self.ready_queue.dequeue()

            chosen = min(
                candidates,
                key=lambda p: (p.remaining_time, p.cpu_burst_time, p.arrival_time, p.pid)
            )
            # Seçilen pid'i kuyruktan çıkar
            remaining_queue = [x for x in self.ready_queue.display() if x != chosen.pid]
            self.ready_queue.clear()
            for x in remaining_queue:
                self.ready_queue.enqueue(x)
            return chosen.pid

        raise ValueError(f"Unsupported scheduling algorithm: {algorithm}")

    def run(self, algorithm="FCFS"):
        """Run all NEW and READY processes using FCFS or non-preemptive SJF."""
        algo = (algorithm or "FCFS").upper()
        if algo not in {"FCFS", "SJF"}:
            raise ValueError(f"Unsupported scheduling algorithm: {algorithm}")

        self.ready_queue.clear()
        self.execution_order = []
        self.state_history = []
        self.timeline = []
        self.metrics = {}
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
        per_process_metrics = []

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

            arrived_snapshot = self.ready_queue.display()
            pid = self._pick_next_pid(algo, arrived_snapshot)

            process = self._change_state(pid, "RUNNING")

            start_time = self.current_time
            execution_time = process.remaining_time
            end_time = start_time + execution_time

            self.execution_order.append(pid)
            self.timeline.append({
                "pid": pid,
                "process_name": process.process_name,
                "start": start_time,
                "end": end_time
            })

            self.manager.update_process(
                pid,
                remaining_time=0
            )

            self.current_time = end_time

            self._change_state(pid, "TERMINATED")
            self.completed_count += 1

            waiting_time = max(0, start_time - process.arrival_time)
            turnaround_time = end_time - process.arrival_time
            response_time = max(0, start_time - process.arrival_time)

            per_process_metrics.append({
                "pid": pid,
                "process_name": process.process_name,
                "arrival_time": process.arrival_time,
                "burst_time": execution_time,
                "start_time": start_time,
                "completion_time": end_time,
                "waiting_time": waiting_time,
                "turnaround_time": turnaround_time,
                "response_time": response_time
            })

        count = len(per_process_metrics)
        avg_waiting = round(
            sum(m["waiting_time"] for m in per_process_metrics) / count, 2
        ) if count else 0.0
        avg_turnaround = round(
            sum(m["turnaround_time"] for m in per_process_metrics) / count, 2
        ) if count else 0.0
        avg_response = round(
            sum(m["response_time"] for m in per_process_metrics) / count, 2
        ) if count else 0.0

        self.metrics = {
            "algorithm": algo,
            "per_process": per_process_metrics,
            "avg_waiting_time": avg_waiting,
            "avg_turnaround_time": avg_turnaround,
            "avg_response_time": avg_response
        }

        return {
            "algorithm": algo,
            "completed_count": self.completed_count,
            "execution_order": self.execution_order.copy(),
            "total_cpu_time": self.current_time,
            "state_history": self.state_history.copy(),
            "timeline": self.timeline.copy(),
            "metrics": self.metrics
        }