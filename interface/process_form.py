
import tkinter as tk
from tkinter import ttk


class ProcessForm(tk.LabelFrame):

    def __init__(self, parent, on_save, on_cancel):

        super().__init__(
            parent,
            text="Process Management",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=15,
            pady=15
        )

        self.on_save = on_save
        self.on_cancel = on_cancel

        self.pack(fill="x", padx=25, pady=10)

        self.entries = {}

        fields = [
            ("PID", "pid"),
            ("Process Name", "name"),
            ("CPU Burst Time", "burst_time"),
            ("Priority", "priority"),
            ("Arrival Time", "arrival_time")
        ]

        for index, (label, key) in enumerate(fields):

            row = index // 3
            column = index % 3

            field_frame = tk.Frame(self, bg="white")

            field_frame.grid(
                row=row,
                column=column,
                padx=10,
                pady=8,
                sticky="ew"
            )

            tk.Label(
                field_frame,
                text=label,
                bg="white",
                font=("Arial", 9, "bold")
            ).pack(anchor="w")

            entry = tk.Entry(
                field_frame,
                width=25
            )

            entry.pack(fill="x", pady=5)

            self.entries[key] = entry

        # Process State

        state_frame = tk.Frame(self, bg="white")

        state_frame.grid(
            row=1,
            column=2,
            padx=10,
            pady=8,
            sticky="ew"
        )

        tk.Label(
            state_frame,
            text="Process State",
            bg="white",
            font=("Arial", 9, "bold")
        ).pack(anchor="w")

        self.state = ttk.Combobox(
            state_frame,
            values=[
                "NEW",
                "READY",
                "RUNNING",
                "WAITING",
                "TERMINATED"
            ],
            state="readonly",
            width=22
        )

        self.state.pack(fill="x", pady=5)
        self.state.set("NEW")

        # Buttons

        button_frame = tk.Frame(self, bg="white")

        button_frame.grid(
            row=2,
            column=0,
            columnspan=3,
            sticky="w",
            padx=10,
            pady=10
        )

        ttk.Button(
            button_frame,
            text="Save Process",
            command=self.save
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="Clear",
            command=self.on_cancel
        ).pack(side="left", padx=5)

        for column in range(3):
            self.grid_columnconfigure(column, weight=1)

    def save(self):

        data = {}

        for key, entry in self.entries.items():
            data[key] = entry.get().strip()

        data["state"] = self.state.get()

        self.on_save(data)

    def load_process(self, process):

        for key, entry in self.entries.items():

            entry.delete(0, tk.END)
            entry.insert(0, str(process[key]))

        self.state.set(process["state"])

    def clear_form(self):

        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.state.set("NEW")
