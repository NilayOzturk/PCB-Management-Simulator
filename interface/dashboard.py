import tkinter as tk
from tkinter import ttk, messagebox

from pcb_model import PCB
from pcb_manager import PCBManager
from data_loader import load_processes
from core.simulation_engine import SimulationEngine

from interface.process_form import ProcessForm
from interface.process_table import ProcessTable
from interface.simulation_panel import SimulationPanel


class Dashboard:

    def __init__(self, window):
        self.window = window
        self.window.title("PCB Management Simulator")
        self.window.geometry("1180x860")
        self.window.minsize(860, 580)
        self.window.configure(bg="#F1F4F8")

        self.canvas = tk.Canvas(self.window, bg="#F1F4F8", highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(
            self.window,
            orient="vertical",
            command=self.canvas.yview
        )
        self.container = tk.Frame(self.canvas, bg="#F1F4F8")

        self.container.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.container,
            anchor="nw"
        )
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind("<Configure>", self._on_canvas_resize)
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.pcb_manager = PCBManager()
        self.simulation_engine = SimulationEngine(self.pcb_manager)
        self.editing_pid = None

        self._load_initial_dataset()

        self.create_header()
        self.create_statistics()
        self.create_process_form()
        self.create_search()
        self.create_process_table()
        self.create_simulation_panel()

        self.refresh_all()

    def _load_initial_dataset(self):
        try:
            load_processes(self.pcb_manager)
        except Exception as exc:
            messagebox.showwarning(
                "Dataset Warning",
                f"Could not load default dataset: {exc}\nStarting with empty PCB list."
            )

    def _pcb_to_dict(self, pcb):
        return {
            "pid": pcb.pid,
            "process_name": pcb.process_name,
            "state": pcb.state,
            "cpu_burst_time": pcb.cpu_burst_time,
            "priority": pcb.priority,
            "arrival_time": pcb.arrival_time,
            "remaining_time": pcb.remaining_time
        }

    def get_processes_data(self):
        return [self._pcb_to_dict(p) for p in self.pcb_manager.display_processes()]

    def _on_canvas_resize(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_mousewheel(self, event):
        if hasattr(self, "process_table") and hasattr(self.process_table, "tree"):
            widget = self.window.winfo_containing(event.x_root, event.y_root)
            if widget is not None and str(widget).startswith(str(self.process_table.tree)):
                return
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    # HEADER

    def create_header(self):
        header = tk.Frame(self.container, bg="#1D3557", padx=25, pady=20)
        header.pack(fill="x", padx=20, pady=(20, 10))

        tk.Label(
            header,
            text="PCB MANAGEMENT SIMULATOR",
            font=("Arial", 20, "bold"),
            bg="#1D3557",
            fg="white"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Process Control Block Management System",
            font=("Arial", 10),
            bg="#1D3557",
            fg="#DCE6F1"
        ).pack(anchor="w", pady=(5, 0))

    # STATISTICS

    def create_statistics(self):
        stats_frame = tk.Frame(self.container, bg="#F1F4F8")
        stats_frame.pack(fill="x", padx=20, pady=10)

        self.stat_labels = {}
        statistics = [
            ("Total Processes", "total"),
            ("Ready", "READY"),
            ("Running", "RUNNING"),
            ("Waiting", "WAITING")
        ]

        for title, key in statistics:
            card = tk.Frame(
                stats_frame,
                bg="white",
                padx=15,
                pady=15,
                highlightbackground="#DCE3EC",
                highlightthickness=1
            )
            card.pack(side="left", expand=True, fill="both", padx=5)

            tk.Label(
                card,
                text=title,
                font=("Arial", 10),
                bg="white",
                fg="#64748B"
            ).pack(anchor="w")

            number = tk.Label(
                card,
                text="0",
                font=("Arial", 23, "bold"),
                bg="white",
                fg="#1D3557"
            )
            number.pack(anchor="w", pady=(8, 0))
            self.stat_labels[key] = number

    def update_statistics(self, processes=None):
        items = processes if processes is not None else self.get_processes_data()
        self.stat_labels["total"].config(text=str(len(items)))
        for state in ["READY", "RUNNING", "WAITING"]:
            count = sum(1 for p in items if p["state"] == state)
            self.stat_labels[state].config(text=str(count))

    # PROCESS FORM & CRUD

    def create_process_form(self):
        self.process_form = ProcessForm(
            self.container,
            self.add_or_update_process,
            self.cancel_edit
        )

    def add_or_update_process(self, data):
        try:
            pid = int(data["pid"])
            burst = int(data["cpu_burst_time"])
            priority = int(data["priority"])
            arrival = int(data["arrival_time"])
        except (ValueError, TypeError):
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid integer values for PID, Burst Time, Priority, and Arrival Time."
            )
            return

        name = data["process_name"].strip()
        state = data["state"]

        if not name:
            messagebox.showerror("Invalid Input", "Process Name cannot be empty.")
            return

        try:
            if self.editing_pid is not None:
                if pid != self.editing_pid:
                    messagebox.showerror(
                        "PID Locked",
                        "PID cannot be changed during update."
                    )
                    return

                current = self.pcb_manager.search_process(self.editing_pid)
                next_remaining = (
                    0 if state == "TERMINATED" else min(current.remaining_time, burst)
                )

                self.pcb_manager.update_process(
                    self.editing_pid,
                    process_name=name,
                    state=state,
                    cpu_burst_time=burst,
                    priority=priority,
                    arrival_time=arrival,
                    remaining_time=next_remaining
                )
                messagebox.showinfo("Success", "Process updated successfully.")
            else:
                remaining = 0 if state == "TERMINATED" else burst
                pcb = PCB(
                    pid=pid,
                    process_name=name,
                    state=state,
                    cpu_burst_time=burst,
                    priority=priority,
                    arrival_time=arrival,
                    remaining_time=remaining
                )
                self.pcb_manager.add_process(pcb)
                messagebox.showinfo("Success", "Process added successfully.")
        except Exception as exc:
            messagebox.showerror("PCB Operation Error", str(exc))
            return

        self.editing_pid = None
        self.process_form.clear_form()
        self.refresh_all()

    # SEARCH & VIEW SIZE

    def create_search(self):
        search_frame = tk.Frame(self.container, bg="#F1F4F8")
        search_frame.pack(fill="x", padx=25, pady=10)

        tk.Label(
            search_frame,
            text="Search Process:",
            font=("Arial", 10, "bold"),
            bg="#F1F4F8"
        ).pack(side="left", padx=(0, 10))

        self.search_entry = tk.Entry(search_frame, font=("Arial", 10), width=30)
        self.search_entry.pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Search",
            command=self.search_process
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Show All",
            command=self.show_all
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Compact View",
            command=self.compact_view
        ).pack(side="left", padx=5)

    def search_process(self):
        keyword = self.search_entry.get().strip().lower()
        all_procs = self.get_processes_data()
        if not keyword:
            self.show_all()
            return

        filtered = [
            p for p in all_procs
            if keyword in str(p["pid"]).lower()
            or keyword in p["process_name"].lower()
        ]
        if hasattr(self.process_table, "set_expanded_view"):
            self.process_table.set_expanded_view(False)
        self.process_table.refresh(filtered)

    def show_all(self):
        self.search_entry.delete(0, tk.END)
        all_procs = self.get_processes_data()
        self.update_statistics(all_procs)
        if hasattr(self.process_table, "set_expanded_view"):
            self.process_table.set_expanded_view(True)
        self.process_table.refresh(all_procs)

    def compact_view(self):
        all_procs = self.get_processes_data()
        self.update_statistics(all_procs)
        if hasattr(self.process_table, "set_expanded_view"):
            self.process_table.set_expanded_view(False)
        self.process_table.refresh(all_procs)

    # PROCESS TABLE

    def create_process_table(self):
        self.process_table = ProcessTable(
            self.container,
            self.edit_process,
            self.delete_process
        )

    def edit_process(self, pid):
        pcb = self.pcb_manager.search_process(pid)
        if pcb is None:
            return
        self.editing_pid = pid
        self.process_form.load_process(self._pcb_to_dict(pcb))

    def delete_process(self, pid):
        confirmed = messagebox.askyesno(
            "Delete Process",
            f"Are you sure you want to delete PID {pid}?"
        )
        if not confirmed:
            return

        try:
            self.pcb_manager.remove_process(pid)
        except Exception as exc:
            messagebox.showerror("Delete Error", str(exc))
            return

        if self.editing_pid == pid:
            self.cancel_edit()
        self.refresh_all()

    def cancel_edit(self):
        self.editing_pid = None
        self.process_form.clear_form()

    # SIMULATION

    def create_simulation_panel(self):
        self.simulation_panel = SimulationPanel(
            self.container,
            self.start_simulation,
            self.compare_algorithms
        )

    def _build_timeline_blocks(self, execution_order):
        blocks = []
        current_time = 0
        for pid in execution_order:
            pcb = self.pcb_manager.search_process(pid)
            duration = pcb.cpu_burst_time if pcb is not None else 1
            start = current_time
            end = current_time + duration
            blocks.append({
                "pid": pid,
                "start": start,
                "end": end
            })
            current_time = end
        return blocks

    def _reset_for_simulation(self, all_procs):
        for pcb in all_procs:
            if pcb.state != "NEW" or pcb.remaining_time != pcb.cpu_burst_time:
                self.pcb_manager.update_process(
                    pcb.pid,
                    state="NEW",
                    remaining_time=pcb.cpu_burst_time
                )

    def start_simulation(self, algorithm="FCFS"):
        all_procs = self.pcb_manager.display_processes()
        if not all_procs:
            messagebox.showwarning(
                "Simulation",
                "There are no processes to simulate."
            )
            return

        self._reset_for_simulation(all_procs)

        try:
            result = self.simulation_engine.run(algorithm=algorithm)
        except Exception as exc:
            messagebox.showerror("Simulation Error", str(exc))
            return

        timeline_blocks = result.get("timeline") or self._build_timeline_blocks(
            result.get("execution_order", [])
        )
        remaining_queue_pids = self.simulation_engine.ready_queue.display()

        self.simulation_panel.show_message(
            f"{result.get('algorithm', algorithm)} simulation completed in {result.get('total_cpu_time', 0)} time units."
        )
        self.simulation_panel.update_results(
            sim_result=result,
            remaining_ready_pids=remaining_queue_pids,
            timeline_blocks=timeline_blocks
        )
        self.refresh_all()

    def compare_algorithms(self):
        all_procs = self.pcb_manager.display_processes()
        if not all_procs:
            messagebox.showwarning(
                "Comparison",
                "There are no processes to compare."
            )
            return

        try:
            self._reset_for_simulation(all_procs)
            fcfs_result = self.simulation_engine.run(algorithm="FCFS")

            self._reset_for_simulation(self.pcb_manager.display_processes())
            sjf_result = self.simulation_engine.run(algorithm="SJF")
        except Exception as exc:
            messagebox.showerror("Comparison Error", str(exc))
            return

        self.simulation_panel.update_comparison(fcfs_result, sjf_result)
        self.simulation_panel.show_message(
            "FCFS and SJF comparison completed on the active process set."
        )
        self.refresh_all()

    # REFRESH

    def refresh_all(self):
        data = self.get_processes_data()
        self.update_statistics(data)
        self.process_table.refresh(data)