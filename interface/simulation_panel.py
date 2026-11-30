
import tkinter as tk
from tkinter import ttk


class SimulationPanel(tk.LabelFrame):

    def __init__(self, parent, on_start):

        super().__init__(
            parent,
            text="Process Simulation",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=15,
            pady=15
        )

        self.pack(fill="x", padx=25, pady=10)

        self.on_start = on_start

        ttk.Button(
            self,
            text="Start Simulation",
            command=self.on_start
        ).pack(anchor="w", pady=5)

        self.message = tk.Label(
            self,
            text="Simulation has not started yet.",
            bg="#EAF0F6",
            fg="#263238",
            padx=10,
            pady=12,
            anchor="w"
        )

        self.message.pack(fill="x", pady=10)

        tk.Label(
            self,
            text="Simulation Results",
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(anchor="w", pady=(5, 5))

        self.results = tk.Label(
            self,
            text="Results will appear after Simulation Engine integration.",
            bg="#F1F4F8",
            fg="#475569",
            padx=10,
            pady=12,
            anchor="w",
            justify="left"
        )

        self.results.pack(fill="x")

    def show_message(self, text):

        self.message.config(text=text)
