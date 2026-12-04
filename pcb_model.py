"""PCB values; transition rules belong to Member 2."""
from dataclasses import dataclass, asdict

STATES = frozenset({"NEW", "READY", "RUNNING", "WAITING", "TERMINATED"})


def validate_pid(pid):
    if type(pid) is not int or pid <= 0:
        raise ValueError("pid must be a positive integer.")


@dataclass(frozen=True, slots=True)
class PCB:
    pid: int
    process_name: str
    state: str
    cpu_burst_time: int
    priority: int
    arrival_time: int
    remaining_time: int

    def __post_init__(self):
        validate_pid(self.pid)
        if not isinstance(self.process_name, str) or not self.process_name.strip():
            raise ValueError("process_name must be a nonempty string.")
        if not isinstance(self.state, str) or self.state not in STATES:
            raise ValueError("state must be NEW, READY, RUNNING, WAITING or TERMINATED.")
        for name in ("cpu_burst_time", "priority", "arrival_time", "remaining_time"):
            if type(getattr(self, name)) is not int:
                raise ValueError(f"{name} must be an integer (not bool).")
        if self.cpu_burst_time <= 0:
            raise ValueError("cpu_burst_time must be greater than zero.")
        if not 1 <= self.priority <= 5:
            raise ValueError("priority must be between 1 and 5.")
        if self.arrival_time < 0:
            raise ValueError("arrival_time must be nonnegative.")
        if not 0 <= self.remaining_time <= self.cpu_burst_time:
            raise ValueError("remaining_time must be between 0 and cpu_burst_time.")

    def to_dict(self):
        return asdict(self)

    def display_info(self):
        print("=== PCB INFORMATION ===")
        for name, value in self.to_dict().items():
            print(f"{name}: {value}")
