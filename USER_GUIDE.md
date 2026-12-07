# User Guide – PCB Management Simulator

1. **Launch:** Run `python main.py` from the project root directory. The application loads 25 processes into the PCB manager and displays summary statistics.
2. **Manage Processes:**
   - **Add:** Fill in PID, Process Name, CPU Burst Time, Priority, Arrival Time, and Process State, then click **Save Process**.
   - **Edit:** Select a row in **Process List**, click **Edit Selected**, modify fields (PID stays locked), and click **Save Process**.
   - **Delete:** Select a row in **Process List**, click **Delete Selected**, and confirm.
   - **Search / View:** Search by PID or name, click **Show All** to expand all records, or click **Compact View** to return to compact height.
3. **Run & Compare Scheduling:**
   - Choose **FCFS** or **SJF** and click **Start Simulation** to inspect state transitions, execution order, Gantt timeline, and average metrics.
   - Click **Compare FCFS vs SJF** to run both algorithms on the current process set and compare average waiting, turnaround, and response times.