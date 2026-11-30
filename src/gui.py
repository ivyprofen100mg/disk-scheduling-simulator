import tkinter as tk
from tkinter import messagebox, ttk

from main import best_results, parse_queue, run_all, validate_inputs

BG = "#0F172A"
PANEL = "#1E293B"
CARD = "#263449"
BORDER = "#334155"
WHITE = "#F8FAFC"
MUTED = "#94A3B8"
BLUE = "#3B82F6"
GREEN = "#10B981"
PURPLE = "#A78BFA"
RED = "#F87171"

ALGORITHMS = ["FCFS", "SSTF", "SCAN"]
COLORS = {"FCFS": BLUE, "SSTF": GREEN, "SCAN": PURPLE}


class DiskSchedulerApp:

    def __init__(self, root):
        self.root = root
        self.cards = {}
        self.labels = {}
        self.tables = {}

        root.title("Disk Scheduling Simulator")
        root.geometry("1100x860")
        root.minsize(900, 700)
        root.configure(bg=BG)

        self.configure_styles()
        self.build_header()
        self.build_inputs()
        self.build_summary()
        self.build_tabs()

    def configure_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure(
            "TNotebook.Tab",
            background=PANEL,
            foreground=MUTED,
            padding=(25, 12),
            font=("Arial", 10, "bold"),
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", BLUE)],
            foreground=[("selected", WHITE)],
        )
        style.configure(
            "TCombobox",
            fieldbackground=CARD,
            background=CARD,
            foreground=WHITE,
            arrowcolor=WHITE,
            padding=8,
        )
        style.configure(
            "Treeview",
            background=CARD,
            fieldbackground=CARD,
            foreground=WHITE,
            rowheight=24,
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background=PANEL,
            foreground=WHITE,
            font=("Arial", 9, "bold"),
        )

    def build_header(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=25, pady=(18, 6))
        tk.Label(
            header,
            text="DISK SCHEDULER",
            bg=BG,
            fg=WHITE,
            font=("Arial", 23, "bold"),
        ).pack(anchor="w")
        tk.Label(
            header,
            text="FCFS, SSTF AND SCAN (ELEVATOR) DISK SCHEDULING SIMULATOR",
            bg=BG,
            fg=MUTED,
            font=("Arial", 9),
        ).pack(anchor="w", pady=4)

    def make_input(self, panel, label, row, column, width=18):
        tk.Label(
            panel,
            text=label,
            bg=PANEL,
            fg=MUTED,
            font=("Arial", 9, "bold"),
        ).grid(row=row, column=column, padx=20, pady=(8, 4), sticky="w")
        entry = tk.Entry(
            panel,
            bg=CARD,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            font=("Arial", 11),
            width=width,
        )
        entry.grid(
            row=row + 1,
            column=column,
            padx=20,
            pady=(0, 8),
            ipady=7,
            sticky="ew",
        )
        return entry

    def make_button(self, panel, text, color, command, column):
        button = tk.Button(
            panel,
            text=text,
            bg=color,
            fg=WHITE,
            activebackground=color,
            activeforeground=WHITE,
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=command,
        )
        button.grid(
            row=4,
            column=column,
            padx=20,
            pady=(0, 18),
            sticky="ew",
            ipady=6,
        )

    def build_inputs(self):
        panel = tk.Frame(
            self.root,
            bg=PANEL,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        panel.pack(fill="x", padx=25, pady=8)
        for column in range(4):
            panel.grid_columnconfigure(column, weight=1)

        tk.Label(
            panel,
            text="SIMULATION CONFIGURATION",
            bg=PANEL,
            fg=WHITE,
            font=("Arial", 12, "bold"),
        ).grid(row=0, column=0, columnspan=4, sticky="w", padx=20, pady=(14, 6))

        self.head_entry = self.make_input(panel, "INITIAL HEAD POSITION", 1, 0)
        self.queue_entry = self.make_input(panel, "REQUEST QUEUE", 1, 1, 30)
        self.min_entry = self.make_input(panel, "MINIMUM CYLINDER", 1, 2)
        self.max_entry = self.make_input(panel, "MAXIMUM CYLINDER", 1, 3)

        tk.Label(
            panel,
            text="INITIAL SCAN DIRECTION",
            bg=PANEL,
            fg=MUTED,
            font=("Arial", 9, "bold"),
        ).grid(row=3, column=0, padx=20, pady=(4, 4), sticky="w")

        self.direction_var = tk.StringVar(value="right")
        ttk.Combobox(
            panel,
            textvariable=self.direction_var,
            values=["right", "left"],
            state="readonly",
            width=16,
        ).grid(row=4, column=0, padx=20, pady=(0, 18), sticky="w")

        self.make_button(panel, "RUN SIMULATION", BLUE, self.run_simulation, 1)
        self.make_button(panel, "CLEAR", RED, self.clear_inputs, 2)

    def build_summary(self):
        frame = tk.Frame(self.root, bg=BG)
        frame.pack(fill="x", padx=25, pady=6)

        for index, name in enumerate(ALGORITHMS):
            card = tk.Frame(
                frame,
                bg=PANEL,
                highlightbackground=BORDER,
                highlightthickness=1,
            )
            card.grid(row=0, column=index, padx=6, sticky="nsew")
            frame.grid_columnconfigure(index, weight=1)

            tk.Label(
                card,
                text=name,
                bg=PANEL,
                fg=COLORS[name],
                font=("Arial", 11, "bold"),
            ).pack(anchor="w", padx=15, pady=(10, 2))

            value = tk.Label(
                card,
                text="---",
                bg=PANEL,
                fg=WHITE,
                font=("Arial", 22, "bold"),
            )
            value.pack(anchor="w", padx=15)

            tk.Label(
                card,
                text="CYLINDERS",
                bg=PANEL,
                fg=MUTED,
                font=("Arial", 8),
            ).pack(anchor="w", padx=15, pady=(0, 10))

            self.cards[name] = value

        best_frame = tk.Frame(
            self.root,
            bg="#123B36",
            highlightbackground=GREEN,
            highlightthickness=1,
        )
        best_frame.pack(fill="x", padx=25, pady=6)

        self.best_label = tk.Label(
            best_frame,
            text="BEST PERFORMANCE: Run a simulation to see results.",
            bg="#123B36",
            fg="#6EE7B7",
            font=("Arial", 10, "bold"),
        )
        self.best_label.pack(anchor="w", padx=15, pady=10)

    def build_tabs(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=25, pady=(6, 14))

        for name in ALGORITHMS:
            tab = tk.Frame(self.notebook, bg=PANEL)
            self.notebook.add(tab, text=name)

            sequence_label = tk.Label(
                tab,
                text="SERVICE SEQUENCE: Waiting for simulation...",
                bg=PANEL,
                fg=WHITE,
                font=("Arial", 10),
                wraplength=1000,
                justify="left",
            )
            sequence_label.pack(anchor="w", padx=18, pady=(12, 4))

            total_label = tk.Label(
                tab,
                text="TOTAL HEAD MOVEMENT: ---",
                bg=PANEL,
                fg=COLORS[name],
                font=("Arial", 12, "bold"),
            )
            total_label.pack(anchor="w", padx=18, pady=(0, 8))

            body = tk.Frame(tab, bg=PANEL)
            body.pack(fill="both", expand=True, padx=18, pady=(0, 14))

            table = ttk.Treeview(
                body,
                columns=("step", "from", "to", "movement", "note"),
                show="headings",
                height=10,
            )
            for column, title, width in [
                ("step", "Step", 80),
                ("from", "From", 140),
                ("to", "To", 140),
                ("movement", "Movement", 160),
                ("note", "Note", 240),
            ]:
                table.heading(column, text=title)
                table.column(column, width=width, anchor="center")
            table.pack(fill="both", expand=True)

            self.labels[name] = (sequence_label, total_label)
            self.tables[name] = table

    def clear_inputs(self):
        for entry in (
            self.head_entry,
            self.queue_entry,
            self.min_entry,
            self.max_entry,
        ):
            entry.delete(0, tk.END)
        self.clear_results()

    def clear_results(self):
        for name in ALGORITHMS:
            self.cards[name].config(text="---")

            sequence_label, total_label = self.labels[name]
            sequence_label.config(text="SERVICE SEQUENCE: Waiting for simulation...")
            total_label.config(text="TOTAL HEAD MOVEMENT: ---")

            table = self.tables[name]
            table.delete(*table.get_children())

        self.best_label.config(text="BEST PERFORMANCE: Run a simulation to see results.")
        self.notebook.select(0)

    def read_int(self, entry, label):
        try:
            return int(entry.get().strip())
        except ValueError:
            raise ValueError(f"{label} must be a whole number.")

    def run_simulation(self):
        try:
            head = self.read_int(self.head_entry, "Initial head position")
            min_cylinder = self.read_int(self.min_entry, "Minimum cylinder")
            max_cylinder = self.read_int(self.max_entry, "Maximum cylinder")
            queue = parse_queue(self.queue_entry.get())
            validate_inputs(head, queue, min_cylinder, max_cylinder)

            results = run_all(
                head,
                queue,
                min_cylinder,
                max_cylinder,
                self.direction_var.get(),
            )
        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))
            return

        for result in results:
            self.show_result(result)

        winners = best_results(results)
        names = " and ".join(item["algorithm"] for item in winners)
        self.best_label.config(
            text=(
                f"BEST PERFORMANCE: {names} "
                f"WITH {winners[0]['total_movement']} CYLINDERS"
            )
        )
        self.notebook.select(0)

    def show_result(self, result):
        name = result["algorithm"]
        total = result["total_movement"]

        self.cards[name].config(text=str(total))

        sequence_label, total_label = self.labels[name]
        sequence_label.config(
            text=(
                f"SERVICE SEQUENCE: {result['initial_head']} (start), "
                + ", ".join(map(str, result["service_sequence"]))
            )
        )
        total_label.config(text=f"TOTAL HEAD MOVEMENT: {total} CYLINDERS")

        table = self.tables[name]
        table.delete(*table.get_children())
        for number, step in enumerate(result["steps"], start=1):
            note = ""
            if result.get("boundary_step") == number - 1:
                note = "Disk boundary"
            table.insert(
                "",
                tk.END,
                values=(number, step["from"], step["to"], step["movement"], note),
            )


def launch_gui():
    root = tk.Tk()
    DiskSchedulerApp(root)
    root.mainloop()


if __name__ == "__main__":
    launch_gui()