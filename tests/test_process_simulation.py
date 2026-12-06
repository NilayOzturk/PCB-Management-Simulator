
import unittest

from pcb_model import PCB
from pcb_manager import PCBManager
from core.process_state import can_transition, transition_process
from core.ready_queue import ReadyQueue
from core.simulation_engine import SimulationEngine


def create_process(pid, burst, arrival=0):
    return PCB(
        pid=pid,
        process_name=f"Process-{pid}",
        state="NEW",
        cpu_burst_time=burst,
        priority=2,
        arrival_time=arrival,
        remaining_time=burst
    )


class ProcessStateTests(unittest.TestCase):

    def test_valid_transitions(self):
        self.assertTrue(can_transition("NEW", "READY"))
        self.assertTrue(can_transition("READY", "RUNNING"))
        self.assertTrue(can_transition("RUNNING", "TERMINATED"))
        self.assertTrue(can_transition("WAITING", "READY"))

    def test_invalid_transitions(self):
        self.assertFalse(can_transition("NEW", "RUNNING"))
        self.assertFalse(can_transition("TERMINATED", "READY"))
        self.assertFalse(can_transition("READY", "WAITING"))

    def test_transition_process(self):
        manager = PCBManager()
        manager.add_process(create_process(101, 5))

        updated = transition_process(manager, 101, "READY")

        self.assertEqual(updated.state, "READY")

    def test_invalid_transition_process(self):
        manager = PCBManager()
        manager.add_process(create_process(101, 5))

        with self.assertRaises(ValueError):
            transition_process(manager, 101, "RUNNING")

        self.assertEqual(manager.search_process(101).state, "NEW")


class ReadyQueueTests(unittest.TestCase):

    def setUp(self):
        self.queue = ReadyQueue()

    def test_fifo_order(self):
        self.queue.enqueue(101)
        self.queue.enqueue(102)
        self.queue.enqueue(103)

        self.assertEqual(self.queue.dequeue(), 101)
        self.assertEqual(self.queue.dequeue(), 102)
        self.assertEqual(self.queue.dequeue(), 103)

    def test_empty_queue(self):
        self.assertTrue(self.queue.is_empty())

        with self.assertRaises(IndexError):
            self.queue.dequeue()

    def test_duplicate_process(self):
        self.queue.enqueue(101)

        with self.assertRaises(ValueError):
            self.queue.enqueue(101)

    def test_queue_size(self):
        self.queue.enqueue(101)
        self.queue.enqueue(102)

        self.assertEqual(self.queue.size(), 2)

    def test_peek(self):
        self.queue.enqueue(101)

        self.assertEqual(self.queue.peek(), 101)
        self.assertEqual(self.queue.size(), 1)


class SimulationEngineTests(unittest.TestCase):

    def setUp(self):
        self.manager = PCBManager()
        self.manager.add_processes([
            create_process(101, 3, 0),
            create_process(102, 2, 1),
            create_process(103, 1, 5)
        ])

        self.engine = SimulationEngine(self.manager)

    def test_simulation_completion(self):
        results = self.engine.run()

        self.assertEqual(results["completed_count"], 3)
        self.assertEqual(results["execution_order"], [101, 102, 103])
        self.assertEqual(results["total_cpu_time"], 6)

    def test_processes_terminated(self):
        self.engine.run()

        for process in self.manager.display_processes():
            self.assertEqual(process.state, "TERMINATED")
            self.assertEqual(process.remaining_time, 0)

    def test_state_history(self):
        results = self.engine.run()

        self.assertEqual(len(results["state_history"]), 9)

    def test_running_process_rejected(self):
        manager = PCBManager()
        manager.add_process(
            PCB(
                pid=104,
                process_name="Running",
                state="RUNNING",
                cpu_burst_time=5,
                priority=2,
                arrival_time=0,
                remaining_time=5
            )
        )

        engine = SimulationEngine(manager)

        with self.assertRaises(ValueError):
            engine.run()


if __name__ == "__main__":
    unittest.main()
