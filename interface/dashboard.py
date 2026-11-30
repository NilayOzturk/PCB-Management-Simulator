
import tkinter as tk
from tkinter import ttk, messagebox

from interface.process_form import ProcessForm
from interface.process_table import ProcessTable
from interface.simulation_panel import SimulationPanel


class Dashboard:

    def __init__(self, window):

        self.window = window

        # Main window settings
        self.window.title("PCB Management Simulator")
        self.window.geometry("1150x780")
        self.window.minsize(850, 600)
        self.window.configure(bg="#F1F4F8")

        # Temporary demonstration data
        self.processes = [
            {
                "pid": 101,
                "name": "Chrome",
                "state": "READY",
                "burst_time": 8,
                "priority": 2,
                "arrival_time": 0,
                "remaining_time": 8
            },
            {
                "pid": 102,
                "name": "Spotify",
                "state": "RUNNING",
                "burst_time": 6,
                "priority": 1,
                "arrival_time": 1,
                "remaining_time": 4
            },
            {
                "pid": 103,
                "name": "Discord",
                "state": "WAITING",
                "burst_time": 5,
                "priority": 3,
                "arrival_time": 2,
                "remaining_time": 5
            },
            {
                "pid": 104,
                "name": "VS Code",
                "state": "NEW",
                "burst_time": 10,
                "priority": 2,
                "arrival_time": 3,
                "remaining_time": 10
            }
        ]

        self.editing_pid = None

        self.create_header()
        self.create_statistics()
        self.create_process_form()
        self.create_search()
        self.create_process_table()
        self.create_simulation_panel()

        self.refresh_all()

    # HEADER

    def create_header(self):

        header = tk.Frame(
            self.window,
            bg="#1D3557",
            padx=25,
            pady=20
        )

        header.pack(fill="x", padx=20, pady=(20, 10))

        title = tk.Label(
            header,
            text="PCB MANAGEMENT SIMULATOR",
            font=("Arial", 20, "bold"),
            bg="#1D3557",
            fg="white"
        )

        title.pack(anchor="w")

        subtitle = tk.Label(
            header,
            text="Process Control Block Management System",
            font=("Arial", 10),
            bg="#1D3557",
            fg="#DCE6F1"
        )

        subtitle.pack(anchor="w", pady=(5, 0))

    # STATISTICS

    def create_statistics(self):

        stats_frame = tk.Frame(
            self.window,
            bg="#F1F4F8"
        )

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

            card.pack(
                side="left",
                expand=True,
                fill="both",
                padx=5
            )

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

    def update_statistics(self):

        self.stat_labels["total"].config(
            text=str(len(self.processes))
        )

        for state in ["READY", "RUNNING", "WAITING"]:

            count = sum(
                1 for p in self.processes
                if p["state"] == state
            )

            self.stat_labels[state].config(text=str(count))

    # PROCESS FORM

    def create_process_form(self):

        self.process_form = ProcessForm(
            self.window,
            self.add_or_update_process,
            self.cancel_edit
        )

    def add_or_update_process(self, data):

        try:

            pid = int(data["pid"])
            burst = int(data["burst_time"])
            priority = int(data["priority"])
            arrival = int(data["arrival_time"])

        except (ValueError, TypeError):

            messagebox.showerror(
                "Invalid Input",
                "Please enter valid numeric values."
            )

            return

        if pid <= 0 or burst <= 0 or priority < 0 or arrival < 0:

            messagebox.showerror(
                "Invalid Input",
                "PID and Burst Time must be positive. "
                "Priority and Arrival Time cannot be negative."
            )

            return

        if not data["name"].strip():

            messagebox.showerror(
                "Invalid Input",
                "Process Name cannot be empty."
            )

            return

        # Check duplicate PID

        for process in self.processes:

            if (
                process["pid"] == pid
                and process["pid"] != self.editing_pid
            ):

                messagebox.showerror(
                    "Duplicate PID",
                    "This PID already exists."
                )

                return

        if self.editing_pid is not None:

            process = next(
                p for p in self.processes
                if p["pid"] == self.editing_pid
            )

            process.update({

                "pid": pid,
                "name": data["name"].strip(),
                "state": data["state"],
                "burst_time": burst,
                "priority": priority,
                "arrival_time": arrival,
                "remaining_time": burst

            })

            messagebox.showinfo(
                "Success",
                "Process updated successfully."
            )

        else:

            new_process = {

                "pid": pid,
                "name": data["name"].strip(),
                "state": data["state"],
                "burst_time": burst,
                "priority": priority,
                "arrival_time": arrival,
                "remaining_time": burst

            }

            self.processes.append(new_process)

            messagebox.showinfo(
                "Success",
                "Process added successfully."
            )

        self.editing_pid = None
        self.process_form.clear_form()
        self.refresh_all()

    # SEARCH

    def create_search(self):

        search_frame = tk.Frame(
            self.window,
            bg="#F1F4F8"
        )

        search_frame.pack(fill="x", padx=25, pady=10)

        tk.Label(
            search_frame,
            text="Search Process:",
            font=("Arial", 10, "bold"),
            bg="#F1F4F8"
        ).pack(side="left", padx=(0, 10))

        self.search_entry = tk.Entry(
            search_frame,
            font=("Arial", 10),
            width=30
        )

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

    def search_process(self):

        keyword = self.search_entry.get().strip().lower()

        filtered = [

            p for p in self.processes

            if keyword in str(p["pid"]).lower()
            or keyword in p["name"].lower()

        ]

        self.process_table.refresh(filtered)

    def show_all(self):

        self.search_entry.delete(0, tk.END)
        self.process_table.refresh(self.processes)

    # PROCESS TABLE

    def create_process_table(self):

        self.process_table = ProcessTable(
            self.window,
            self.edit_process,
            self.delete_process
        )

    def edit_process(self, pid):

        process = next(
            (p for p in self.processes if p["pid"] == pid),
            None
        )

        if process is None:
            return

        self.editing_pid = pid

        self.process_form.load_process(process)

    def delete_process(self, pid):

        confirmed = messagebox.askyesno(
            "Delete Process",
            f"Are you sure you want to delete PID {pid}?"
        )

        if not confirmed:
            return

        self.processes = [
            p for p in self.processes
            if p["pid"] != pid
        ]

        if self.editing_pid == pid:
            self.cancel_edit()

        self.refresh_all()

    def cancel_edit(self):

        self.editing_pid = None
        self.process_form.clear_form()

    # SIMULATION PANEL

    def create_simulation_panel(self):

        self.simulation_panel = SimulationPanel(
            self.window,
            self.start_simulation
        )

    def start_simulation(self):

        if not self.processes:

            messagebox.showwarning(
                "Simulation",
                "There are no processes to simulate."
            )

            return

        self.simulation_panel.show_message(
            "Interface is ready. Waiting for Simulation Engine integration."
        )

    # REFRESH

    def refresh_all(self):

        self.update_statistics()
        self.process_table.refresh(self.processes)
