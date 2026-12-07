# PCB Management Simulator – Test Report

## 1. Overview
This document records the verification and testing of the **PCB Management Simulator** application across PCB management, FIFO scheduling simulation, UI visualizations, and invalid input handling.

- **Dataset:** 25 process records loaded from `data/processes.json` (`P1`–`P25`).
- **Modules Integrated:** `PCBManager` & dataset loader (Member 1), `SimulationEngine` / `ReadyQueue` / `process_state` (Member 2), and Tkinter UI & visualizations (Member 3).

## 2. Functional Tests
| Test ID | Scenario | Input / Steps | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC01 | Add Process | PID `500`, Name `TestApp`, Burst `5`, Priority `2`, Arrival `0`, State `NEW` -> Save Process | Process added to PCB and visible in table; total count updates | Added to table with confirmation message | PASS |
| TC02 | Update Process | Select PID `500` -> Edit Selected -> Priority `3` -> Save Process | Priority updated in PCB and displayed as `3` in table | Priority updated to `3` and reflected in table | PASS |
| TC03 | Delete Process | Select PID `500` -> Delete Selected -> Confirm | Process removed from PCB and table; count updates | Removed from table after confirmation | PASS |
| TC04 | Run Simulation | Click Start Simulation with loaded processes | Simulation executes, updates states/queue/Gantt timeline, and shows results | Completed in `70` time units (`25` completed); timeline and results updated | PASS |
| TC05 | Show All & Compact View | Click Show All, then click Compact View | Show All displays full list in expanded view; Compact View restores compact table height | Expanded all records and restored compact view cleanly | PASS |

## 3. Invalid Input & Boundary Tests
| Test ID | Input / Condition | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC06 | Duplicate PID | Enter an existing PID and save | Rejected with error dialog; application remains responsive | Rejected with error message | PASS |
| TC07 | Negative Burst Time | Enter `-5` for CPU Burst Time | Rejected with error dialog; record not added | Rejected with invalid input message | PASS |
| TC08 | Negative Priority / Arrival Time | Enter negative value for Priority or Arrival Time | Rejected with error dialog; record not added | Rejected with invalid input message | PASS |
| TC09 | Empty PID or Process Name | Leave PID or Process Name blank and save | Rejected with error dialog; record not added | Rejected with error message | PASS |
| TC10 | Empty Process List Simulation | Click Start Simulation with 0 processes | Warning shown; simulation does not execute | Warning shown; simulation did not run | PASS |

## 4. Integration & Visualization Checks
| Area | Check | Expected Result | Status |
|---|---|---|---|
| PCB <-> Dashboard | Initial dataset load & CRUD sync | 25 processes loaded; add/edit/delete sync with `PCBManager` | PASS |
| Dashboard <-> SimulationEngine | Start Simulation flow | Processes run through scheduling engine and update UI | PASS |
| State Diagram | Five-state model (`NEW`, `READY`, `RUNNING`, `WAITING`, `TERMINATED`) | Transitions and active states reflect simulation history | PASS |
| Ready Queue & Order | Queue status & execution sequence | Queue state and execution order match simulation output | PASS |
| Simulation Timeline | Gantt chart intervals | Blocks and start/end times match execution intervals | PASS |
| Simulation Results | Summary metrics | Completed count, total CPU time, order, and intervals displayed | PASS |

## 5. Manual Simulation Verification
Using FIFO scheduling by `arrival_time` and `pid` on the first three processes (`P1`, `P2`, `P3`):
- **P1** (`arrival=0`, `burst=2`): executes `[0-2]`, finishes at `t=2`.
- **P2** (`arrival=1`, `burst=1`): executes `[2-3]`, finishes at `t=3`.
- **P3** (`arrival=1`, `burst=2`): executes `[3-5]`, finishes at `t=5`.

These intervals match the Gantt timeline (`P1 [0-2]`, `P2 [2-3]`, `P3 [3-5]`) and total simulation time (`70` time units across all 25 processes).

## 6. Issues & Fixes Log
- Nested `core/core/ready_queue.py` path caused `ModuleNotFoundError` on startup; moved `ready_queue.py` under `core/` and verified launch.
- Table scrolling and full dataset inspection improved with table-scoped mousewheel scrolling, `Show All` expansion, and `Compact View` toggle.