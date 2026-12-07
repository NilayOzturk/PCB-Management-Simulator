# Process Control Block Management Simulator

An educational Operating Systems project developed using **Python** and **Tkinter**. The application demonstrates Process Control Block (PCB) management, process state transitions, Ready Queue operations, and CPU scheduling algorithms through an interactive graphical interface.

## 1. Project Overview

The Process Control Block Management Simulator illustrates how an operating system manages processes and allocates CPU resources.

Users can manage process records, observe process states, execute CPU scheduling simulations, and compare scheduling results using different algorithms.

## 2. Main Features

### PCB and Process Management

- Load and manage 25 predefined process records.
- Add new processes.
- Update existing process information.
- Delete processes.
- Search processes by PID or other supported attributes.
- Validate process information and prevent duplicate PIDs.

### Process State Management

The application models the following five process states:

- `NEW`
- `READY`
- `RUNNING`
- `WAITING`
- `TERMINATED`

Valid state transitions are managed according to the simulation logic.

### Ready Queue

- Uses a FIFO (First In, First Out) queue structure.
- Organizes processes waiting for CPU execution.
- Visualizes the queue and execution sequence.

### CPU Scheduling Algorithms

The simulator supports two CPU scheduling algorithms:

**First Come First Served (FCFS)**

- Executes available processes according to arrival time.
- Uses a non-preemptive scheduling approach.

**Shortest Job First (SJF)**

- Selects the available process with the shortest CPU burst time.
- Uses non-preemptive scheduling.

### Simulation Results and Visualization

The application provides visual representations of:

- Process State Diagram
- Ready Queue
- Process Execution Sequence
- Gantt Chart / Timeline
- Scheduling Results
- FCFS and SJF Performance Comparison

Supported performance metrics:

- Waiting Time
- Turnaround Time
- Response Time

## 3. Dataset

The simulator uses a dataset containing **25 process records** stored in:

`data/processes.json`

Each process contains the following attributes:

| Attribute | Description |
|---|---|
| PID | Unique process identifier |
| Process Name | Process name |
| State | Current process state |
| CPU Burst Time | Required CPU execution time |
| Priority | Process priority |
| Arrival Time | Time when the process enters the system |
| Remaining Time | CPU time remaining for execution |

All 25 predefined process records are included in the project dataset.

Initially, all processes have the `NEW` state, and their remaining time equals their CPU burst time.

## 4. Technologies Used

- Python 3
- Tkinter / ttk
- JSON
- Python Collections (such as `deque`, where applicable)

## 5. Project Structure

```text
PCB-Management-Simulator/
│
├── main.py
│
├── data/
│   └── processes.json
│
├── tests/
│
├── docs/
│
└── README.md
```

*Note: Additional Python modules and folders may exist depending on the final project organization.*

## 6. Installation and Execution

### Prerequisites

- Python 3.10 or later recommended.
- Tkinter (normally included with standard Python installations).

### Step 1: Clone the Repository

```bash
git clone https://github.com/NilayOzturk/PCB-Management-Simulator.git
```

### Step 2: Open the Project Directory

```bash
cd PCB-Management-Simulator
```

### Step 3: Run the Application

```bash
python main.py
```

On Windows, you can also use:

```powershell
py main.py
```

The graphical application window should open.

## 7. Validation and Testing

The project validation workflow covers:

- Loading the predefined process dataset.
- Searching for an existing process.
- Updating process attributes.
- Removing a process.
- Rejecting duplicate process IDs.
- Checking invalid process inputs.
- Running FCFS and SJF simulations.
- Reviewing simulation outputs and performance metrics.

Automated test results should be documented using the actual test execution output.

## 8. Project Objectives

- Understand the role of the Process Control Block in process management.
- Demonstrate process state transitions.
- Understand Ready Queue operations.
- Compare FCFS and non-preemptive SJF scheduling.
- Analyze CPU scheduling performance using standard metrics.
- Visualize Operating Systems concepts through an interactive simulator.

## 9. Team Contributions

The project was developed collaboratively by three team members.

Individual responsibilities include:

- PCB and dataset management.
- Simulation engine development.
- Graphical user interface development.
- Module integration and testing.
- Final demonstration and presentation.

See the project report for the detailed contribution breakdown.

## 10. Academic Purpose

This application is designed for educational purposes. It simulates selected Operating Systems concepts in a user-space Python application and does not modify or interact with actual kernel-level process management.

## 11. License

Developed as part of a university Operating Systems course project.