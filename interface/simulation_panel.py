import tkinter as tk
from tkinter import ttk


STATES = ["NEW", "READY", "RUNNING", "WAITING", "TERMINATED"]
STATE_BOX_COLORS = {
    "NEW": "#E2E8F0",
    "READY": "#DBEAFE",
    "RUNNING": "#DCFCE7",
    "WAITING": "#FEF3C7",
    "TERMINATED": "#FEE2E2"
}


class SimulationPanel(tk.LabelFrame):

    def __init__(self, parent, on_start, on_compare):
        super().__init__(
            parent,
            text="Process Simulation, Metrics & Visualizations",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=15,
            pady=15
        )
        self.pack(fill="x", padx=25, pady=10)
        self.on_start = on_start
        self.on_compare = on_compare

        controls = tk.Frame(self, bg="white")
        controls.pack(fill="x", pady=(0, 8))

        tk.Label(
            controls,
            text="Scheduling Algorithm:",
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(side="left", padx=(0, 8))

        self.algorithm_var = tk.StringVar(value="FCFS")
        self.algorithm_combo = ttk.Combobox(
            controls,
            textvariable=self.algorithm_var,
            values=["FCFS", "SJF"],
            state="readonly",
            width=12
        )
        self.algorithm_combo.pack(side="left", padx=(0, 12))

        ttk.Button(
            controls,
            text="Start Simulation",
            command=self._handle_start
        ).pack(side="left", padx=4)

        ttk.Button(
            controls,
            text="Compare FCFS vs SJF",
            command=self.on_compare
        ).pack(side="left", padx=4)

        self.message = tk.Label(
            self,
            text="Simulation has not started yet.",
            bg="#EAF0F6",
            fg="#263238",
            padx=10,
            pady=10,
            anchor="w"
        )
        self.message.pack(fill="x", pady=(4, 12))

        # Process State Diagram (Canvas)
        tk.Label(
            self,
            text="Process State Diagram",
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.state_canvas = tk.Canvas(
            self,
            height=115,
            bg="#F8FAFC",
            highlightbackground="#CBD5E1",
            highlightthickness=1
        )
        self.state_canvas.pack(fill="x", pady=(4, 12))
        self.draw_state_diagram(active_states=set(), transitions=[])

        # Ready Queue & Execution Order
        tk.Label(
            self,
            text="Ready Queue & Execution Sequence",
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.queue_label = tk.Label(
            self,
            text="Ready Queue: [Empty]  |  Execution Order: -",
            bg="#F1F4F8",
            fg="#1E293B",
            padx=10,
            pady=8,
            anchor="w",
            justify="left",
            wraplength=1040
        )
        self.queue_label.pack(fill="x", pady=(4, 12))

        # Simulation Timeline (Gantt Chart Canvas)
        tk.Label(
            self,
            text="Simulation Timeline (Gantt)",
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.timeline_canvas = tk.Canvas(
            self,
            height=95,
            bg="#F8FAFC",
            highlightbackground="#CBD5E1",
            highlightthickness=1
        )
        self.timeline_canvas.pack(fill="x", pady=(4, 12))
        self.draw_timeline([])

        # Simulation Results & Metrics
        tk.Label(
            self,
            text="Simulation Results & Scheduling Metrics",
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.results = tk.Label(
            self,
            text="Results will appear after running the simulation.",
            bg="#F1F4F8",
            fg="#1E293B",
            padx=10,
            pady=10,
            anchor="w",
            justify="left",
            wraplength=1040
        )
        self.results.pack(fill="x", pady=(4, 12))

        # Algorithm Comparison (FCFS vs SJF)
        tk.Label(
            self,
            text="Algorithm Comparison (FCFS vs SJF)",
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.comparison_label = tk.Label(
            self,
            text="Click 'Compare FCFS vs SJF' to run both algorithms on the current process set and compare metrics.",
            bg="#F8FAFC",
            fg="#334155",
            padx=10,
            pady=10,
            anchor="w",
            justify="left",
            wraplength=1040
        )
        self.comparison_label.pack(fill="x", pady=(4, 0))

    def _handle_start(self):
        self.on_start(self.algorithm_var.get())

    def show_message(self, text):
        self.message.config(text=text)

    def draw_state_diagram(self, active_states, transitions):
        self.state_canvas.delete("all")
        box_w = 135
        box_h = 42
        gap = 35
        start_x = 20
        y = 22

        for idx, state in enumerate(STATES):
            x1 = start_x + idx * (box_w + gap)
            y1 = y
            x2 = x1 + box_w
            y2 = y1 + box_h

            is_active = state in active_states
            fill = STATE_BOX_COLORS[state]
            outline = "#0F172A" if is_active else "#64748B"
            width = 3 if is_active else 1

            self.state_canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=fill,
                outline=outline,
                width=width
            )
            self.state_canvas.create_text(
                (x1 + x2) / 2,
                (y1 + y2) / 2,
                text=state,
                font=("Arial", 9, "bold"),
                fill="#0F172A"
            )

            if idx < len(STATES) - 1:
                nx1 = x2 + gap
                self.state_canvas.create_line(
                    x2, (y1 + y2) / 2,
                    nx1, (y1 + y2) / 2,
                    arrow=tk.LAST,
                    fill="#334155",
                    width=1.5
                )

        if transitions:
            last_text = "  |  ".join(
                f"t={item['time']}: P{item['pid']} ({item['from']}->{item['to']})"
                for item in transitions[-4:]
            )
        else:
            last_text = "No state transitions recorded yet."

        self.state_canvas.create_text(
            20, 88,
            anchor="w",
            text=f"Recent Transitions: {last_text}",
            font=("Arial", 8),
            fill="#334155"
        )

    def draw_timeline(self, blocks):
        self.timeline_canvas.delete("all")
        if not blocks:
            self.timeline_canvas.create_text(
                20, 45,
                anchor="w",
                text="Timeline will appear after simulation completes.",
                font=("Arial", 9),
                fill="#64748B"
            )
            return

        total_end = max(b["end"] for b in blocks)
        if total_end <= 0:
            return

        usable_w = max(self.timeline_canvas.winfo_width() - 40, 400)
        scale = usable_w / total_end
        x_cursor = 20
        y1, y2 = 18, 56

        palette = ["#93C5FD", "#86EFAC", "#FDE68A", "#FCA5A5", "#C4B5FD"]

        for idx, block in enumerate(blocks):
            w = max((block["end"] - block["start"]) * scale, 26)
            x2 = x_cursor + w
            color = palette[idx % len(palette)]

            self.timeline_canvas.create_rectangle(
                x_cursor, y1, x2, y2,
                fill=color,
                outline="#1E293B"
            )
            self.timeline_canvas.create_text(
                (x_cursor + x2) / 2,
                (y1 + y2) / 2,
                text=f"P{block['pid']}",
                font=("Arial", 9, "bold"),
                fill="#0F172A"
            )
            self.timeline_canvas.create_text(
                x_cursor, y2 + 12,
                anchor="w",
                text=str(block["start"]),
                font=("Arial", 8),
                fill="#475569"
            )
            x_cursor = x2

        self.timeline_canvas.create_text(
            x_cursor, y2 + 12,
            anchor="e",
            text=str(total_end),
            font=("Arial", 8, "bold"),
            fill="#0F172A"
        )

    def update_results(self, sim_result, remaining_ready_pids, timeline_blocks):
        algo = sim_result.get("algorithm", "FCFS")
        exec_order = sim_result.get("execution_order", [])
        completed = sim_result.get("completed_count", 0)
        total_time = sim_result.get("total_cpu_time", 0)
        history = sim_result.get("state_history", [])
        metrics = sim_result.get("metrics", {})

        avg_wait = metrics.get("avg_waiting_time", 0.0)
        avg_tat = metrics.get("avg_turnaround_time", 0.0)
        avg_resp = metrics.get("avg_response_time", 0.0)

        queue_str = (
            ", ".join(f"P{pid}" for pid in remaining_ready_pids)
            if remaining_ready_pids else "Empty"
        )
        exec_str = (
            " -> ".join(f"P{pid}" for pid in exec_order)
            if exec_order else "-"
        )

        self.queue_label.config(
            text=f"[{algo}] Ready Queue (End of Sim): [{queue_str}]   |   Execution Order: {exec_str}"
        )

        active_states = {h["to"] for h in history}
        self.draw_state_diagram(active_states=active_states, transitions=history)
        self.draw_timeline(timeline_blocks)

        timeline_summary = ", ".join(
            f"P{b['pid']} [{b['start']}-{b['end']}]" for b in timeline_blocks
        ) or "-"

        self.results.config(
            text=(
                f"Algorithm: {algo}   |   Completed Processes: {completed}   |   Total CPU Time: {total_time}\n"
                f"Avg Waiting Time: {avg_wait}   |   Avg Turnaround Time: {avg_tat}   |   Avg Response Time: {avg_resp}\n"
                f"Execution Order: {exec_str}\n"
                f"Intervals: {timeline_summary}"
            )
        )

    def update_comparison(self, fcfs_result, sjf_result):
        fcfs_m = fcfs_result.get("metrics", {})
        sjf_m = sjf_result.get("metrics", {})

        f_wait = fcfs_m.get("avg_waiting_time", 0.0)
        s_wait = sjf_m.get("avg_waiting_time", 0.0)
        f_tat = fcfs_m.get("avg_turnaround_time", 0.0)
        s_tat = sjf_m.get("avg_turnaround_time", 0.0)
        f_resp = fcfs_m.get("avg_response_time", 0.0)
        s_resp = sjf_m.get("avg_response_time", 0.0)

        better_wait = "SJF" if s_wait < f_wait else ("FCFS" if f_wait < s_wait else "Tie")
        better_tat = "SJF" if s_tat < f_tat else ("FCFS" if f_tat < s_tat else "Tie")

        self.comparison_label.config(
            text=(
                f"FCFS  -> Avg Waiting: {f_wait} | Avg Turnaround: {f_tat} | Avg Response: {f_resp} | Total Time: {fcfs_result.get('total_cpu_time', 0)}\n"
                f"SJF   -> Avg Waiting: {s_wait} | Avg Turnaround: {s_tat} | Avg Response: {s_resp} | Total Time: {sjf_result.get('total_cpu_time', 0)}\n"
                f"Summary -> Lower Avg Waiting Time: {better_wait} | Lower Avg Turnaround Time: {better_tat}"
            )
        )