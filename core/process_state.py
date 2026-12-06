
"""Process state management and valid transition rules."""

VALID_TRANSITIONS = {
    "NEW": {"READY"},
    "READY": {"RUNNING"},
    "RUNNING": {"READY", "WAITING", "TERMINATED"},
    "WAITING": {"READY"},
    "TERMINATED": set()
}


def can_transition(current_state, new_state):
    """Check whether a state transition is allowed."""
    if current_state not in VALID_TRANSITIONS:
        return False

    return new_state in VALID_TRANSITIONS[current_state]


def transition_process(manager, pid, new_state):
    """Change a process state if the transition is valid."""

    process = manager.search_process(pid)

    if process is None:
        raise KeyError(f"Process with pid {pid} does not exist.")

    if not can_transition(process.state, new_state):
        raise ValueError(
            f"Invalid transition: {process.state} -> {new_state}"
        )

    return manager.update_process(pid, state=new_state)
