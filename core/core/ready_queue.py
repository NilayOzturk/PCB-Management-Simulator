
"""FIFO Ready Queue management."""

from collections import deque
from pcb_model import validate_pid


class ReadyQueue:

    def __init__(self):
        self._queue = deque()

    def enqueue(self, pid):
        """Add a process to the end of the queue."""
        validate_pid(pid)

        if pid in self._queue:
            raise ValueError(f"Process {pid} is already in the queue.")

        self._queue.append(pid)

    def dequeue(self):
        """Remove and return the first process."""
        if self.is_empty():
            raise IndexError("Ready Queue is empty.")

        return self._queue.popleft()

    def peek(self):
        """Return the first process without removing it."""
        if self.is_empty():
            return None

        return self._queue[0]

    def is_empty(self):
        return len(self._queue) == 0

    def size(self):
        return len(self._queue)

    def contains(self, pid):
        return pid in self._queue

    def clear(self):
        self._queue.clear()

    def display(self):
        return list(self._queue)
