import tkinter as tk
from tkinter import ttk


STATE_COLORS = {
    "NEW": "#64748B",        # Gri
    "READY": "#2563EB",      # Mavi
    "RUNNING": "#16A34A",    # Yeşil
    "WAITING": "#D97706",    # Turuncu
    "TERMINATED": "#DC2626"  # Kırmızı
}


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
        self.pack(fill="both", expand=True, padx=25, pady=10)

        columns = (
            "PID",
            "Name",
            "State",
            "Burst Time",
            "Priority",
            "Arrival Time",
            "Remaining Time"
        )

        tree_container = tk.Frame(self, bg="white")
        tree_container.pack(fill="both", expand=True, pady=10)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical")
        self.tree = ttk.Treeview(
            tree_container,
            columns=columns,
            show="headings",
            height=9,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tree.yview)

        for column in columns:
            self.tree.heading(column, text=column)
            width = 180 if column == "Name" else 115
            self.tree.column(column, width=width, anchor="center")

        for state_name, color in STATE_COLORS.items():
            self.tree.tag_configure(state_name, foreground=color)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # İmleç tablonun üzerindeyken sayfa kaymasın, yalnızca tablo kaysın
        self.tree.bind("<MouseWheel>", self._on_tree_mousewheel)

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

    def _on_tree_mousewheel(self, event):
        self.tree.yview_scroll(int(-1 * (event.delta / 120)), "units")
        return "break"

    def set_expanded_view(self, expanded=True):
        # Show All basıldığında tüm kayıtların tablo halinde görünmesi için yüksekliği aç
        self.tree.configure(height=25 if expanded else 9)

    def refresh(self, processes):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for process in processes:
            state = process["state"]
            tag = state if state in STATE_COLORS else ""

            self.tree.insert(
                "",
                "end",
                values=(
                    process["pid"],
                    process["process_name"],
                    state,
                    process["cpu_burst_time"],
                    process["priority"],
                    process["arrival_time"],
                    process["remaining_time"]
                ),
                tags=(tag,)
            )

        self.tree.yview_moveto(0.0)
        children = self.tree.get_children()
        if children:
            self.tree.see(children[0])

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