"""Member 1 API demonstration, not the team's user interface."""
from data_loader import load_processes
from pcb_manager import PCBManager
from pcb_model import PCB


def main():
    manager = PCBManager()
    try:
        loaded = load_processes(manager)
    except ValueError as exc:
        print(f"Dataset error: {exc}")
        return 1
    print(f"Loaded {len(loaded)} processes.")
    for process in manager.display_processes():
        print(process.to_dict())
    manager.add_process(PCB(999, "Demo Process", "NEW", 4, 3, 0, 4))
    print("Search:", manager.search_process(999))
    print("Update:", manager.update_process(999, priority=2))
    print("Remove:", manager.remove_process(999))
    try:
        manager.add_process(loaded[0])
    except ValueError as exc:
        print("Expected validation error:", exc)
    print(f"Final count: {len(manager.display_processes())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
