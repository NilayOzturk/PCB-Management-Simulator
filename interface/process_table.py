
import tkinter as tk
from tkinter import ttk


class ProcessTable(tk.LabelFrame):

    def __init__(self, parent, on_edit, on_delete):

        super().__init__(
            parent,
            text="Process List",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=10,
            pady=10
        )

        self.on_edit = on_edit
        self.on_delete = on_delete

        self.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        columns = (
            "PID",
            "Name",
            "State",
            "Burst Time",
            "Priority",
            "Arrival Time",
            "Remaining Time"
        )

        self.tree = ttk.Treeview(
            self,
            columns=columns,
            show="headings",
            height=7
        )

        for column in columns:

            self.tree.heading(
                column,
                text=column
            )

            self.tree.column(
                column,
                width=125,
                anchor="center"
            )

        self.tree.pack(
            fill="both",
            expand=True,
            pady=10
        )

        # Action buttons

        buttons = tk.Frame(self, bg="white")
        buttons.pack(anchor="e", pady=5)

        ttk.Button(
            buttons,
            text="Edit Selected",
            command=self.edit_selected
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons,
            text="Delete Selected",
            command=self.delete_selected
        ).pack(side="left", padx=5)

    def refresh(self, processes):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for process in processes:

            self.tree.insert(
                "",
                "end",
                values=(
                    process["pid"],
                    process["name"],
                    process["state"],
                    process["burst_time"],
                    process["priority"],
                    process["arrival_time"],
                    process["remaining_time"]
                )
            )

    def get_selected_pid(self):

        selected = self.tree.selection()

        if not selected:
            return None

        values = self.tree.item(selected[0], "values")

        return int(values[0])

    def edit_selected(self):

        pid = self.get_selected_pid()

        if pid is not None:
            self.on_edit(pid)

    def delete_selected(self):

        pid = self.get_selected_pid()

        if pid is not None:
            self.on_delete(pid)
