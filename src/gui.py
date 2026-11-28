import tkinter as tk
from tkinter import ttk, messagebox

from fcfs import run_fcfs
from sstf import run_sstf
from scan import run_scan


# COLORS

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


# MAIN WINDOW

root = tk.Tk()
root.title("Disk Scheduling Simulator")
root.geometry("1100x850")
root.minsize(900, 700)
root.configure(bg=BG)


# STYLES

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TNotebook",
    background=BG,
    borderwidth=0
)

style.configure(
    "TNotebook.Tab",
    background=PANEL,
    foreground=MUTED,
    padding=(25, 12),
    font=("Arial", 10, "bold")
)

style.map(
    "TNotebook.Tab",
    background=[("selected", BLUE)],
    foreground=[("selected", WHITE)]
)

style.configure(
    "TCombobox",
    fieldbackground=CARD,
    background=CARD,
    foreground=WHITE,
    arrowcolor=WHITE,
    padding=8
)

style.configure(
    "TEntry",
    fieldbackground=CARD,
    foreground=WHITE,
    padding=9
)

style.configure(
    "TLabel",
    background=PANEL,
    foreground=WHITE,
    font=("Arial", 10)
)


# HEADER

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=25, pady=(20, 10))

title = tk.Label(
    header,
    text="DISK SCHEDULER",
    bg=BG,
    fg=WHITE,
    font=("Arial", 23, "bold")
)
title.pack(anchor="w")

subtitle = tk.Label(
    header,
    text="DISK MANAGEMENT AND SCHEDULING SYSTEM",
    bg=BG,
    fg=MUTED,
    font=("Arial", 9)
)
subtitle.pack(anchor="w", pady=4)


# INPUT PANEL

input_panel = tk.Frame(
    root,
    bg=PANEL,
    highlightbackground=BORDER,
    highlightthickness=1
)
input_panel.pack(fill="x", padx=25, pady=10)

tk.Label(
    input_panel,
    text="SIMULATION CONFIGURATION",
    bg=PANEL,
    fg=WHITE,
    font=("Arial", 12, "bold")
).grid(row=0, column=0, columnspan=4, sticky="w",
       padx=20, pady=(18, 12))


def create_input(label, row, column, default=""):

    tk.Label(
        input_panel,
        text=label,
        bg=PANEL,
        fg=MUTED,
        font=("Arial", 9, "bold")
    ).grid(
        row=row,
        column=column,
        padx=20,
        pady=(8, 5),
        sticky="w"
    )

    entry = tk.Entry(
        input_panel,
        bg=CARD,
        fg=WHITE,
        insertbackground=WHITE,
        relief="flat",
        font=("Arial", 11),
        width=25
    )

    entry.grid(
        row=row + 1,
        column=column,
        padx=20,
        pady=(0, 12),
        ipady=9,
        sticky="ew"
    )

    if default:
        entry.insert(0, default)

    return entry


head_entry = create_input(
    "INITIAL HEAD POSITION", 1, 0
)

queue_entry = create_input(
    "REQUEST QUEUE", 1, 1
)

max_entry = create_input(
    "MAXIMUM CYLINDER", 1, 2, "199"
)


# SCAN DIRECTION

tk.Label(
    input_panel,
    text="SCAN DIRECTION",
    bg=PANEL,
    fg=MUTED,
    font=("Arial", 9, "bold")
).grid(
    row=3,
    column=0,
    padx=20,
    pady=(5, 5),
    sticky="w"
)

direction_var = tk.StringVar(value="right")

direction_box = ttk.Combobox(
    input_panel,
    textvariable=direction_var,
    values=["right", "left"],
    state="readonly",
    width=22
)

direction_box.grid(
    row=4,
    column=0,
    padx=20,
    pady=(0, 20),
    sticky="w"
)


# RUN BUTTON

run_button = tk.Button(
    input_panel,
    text="RUN SIMULATION",
    bg=BLUE,
    fg=WHITE,
    activebackground="#2563EB",
    activeforeground=WHITE,
    font=("Arial", 11, "bold"),
    relief="flat",
    cursor="hand2",
    command=lambda: run_simulation()
)

run_button.grid(
    row=4,
    column=1,
    padx=20,
    pady=(0, 20),
    sticky="ew",
    ipady=8
)


# SUMMARY CARDS

summary_frame = tk.Frame(root, bg=BG)
summary_frame.pack(fill="x", padx=25, pady=10)

summary_cards = {}

for i, (name, color) in enumerate([
    ("FCFS", BLUE),
    ("SSTF", GREEN),
    ("SCAN", PURPLE)
]):

    card = tk.Frame(
        summary_frame,
        bg=PANEL,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    card.grid(
        row=0,
        column=i,
        padx=6,
        sticky="nsew"
    )

    summary_frame.grid_columnconfigure(i, weight=1)

    tk.Label(
        card,
        text=name,
        bg=PANEL,
        fg=color,
        font=("Arial", 11, "bold")
    ).pack(anchor="w", padx=15, pady=(12, 3))

    value = tk.Label(
        card,
        text="---",
        bg=PANEL,
        fg=WHITE,
        font=("Arial", 23, "bold")
    )

    value.pack(anchor="w", padx=15)

    tk.Label(
        card,
        text="CYLINDERS",
        bg=PANEL,
        fg=MUTED,
        font=("Arial")
    ).pack(anchor="w", padx=15, pady=(0, 12))

    summary_cards[name] = value


# BEST RESULT

best_frame = tk.Frame(
    root,
    bg="#123B36",
    highlightbackground=GREEN,
    highlightthickness=1
)
best_frame.pack(fill="x", padx=25, pady=8)

best_label = tk.Label(
    best_frame,
    text="BEST PERFORMANCE: Run a simulation to see results.",
    bg="#123B36",
    fg="#6EE7B7",
    font=("Arial", 10, "bold")
)

best_label.pack(anchor="w", padx=15, pady=13)


# GRAPH TABS

notebook = ttk.Notebook(root)
notebook.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=12
)

canvases = {}
result_labels = {}

algorithm_colors = {
    "FCFS": BLUE,
    "SSTF": GREEN,
    "SCAN": PURPLE
}


for algorithm in ["FCFS", "SSTF", "SCAN"]:

    tab = tk.Frame(notebook, bg=PANEL)

    notebook.add(tab, text=algorithm)

    sequence_label = tk.Label(
        tab,
        text="SERVICE SEQUENCE: Waiting for simulation...",
        bg=PANEL,
        fg=WHITE,
        font=("Arial", 10),
        wraplength=900,
        justify="left"
    )

    sequence_label.pack(
        anchor="w",
        padx=18,
        pady=(15, 5)
    )

    total_label = tk.Label(
        tab,
        text="TOTAL HEAD MOVEMENT: ---",
        bg=PANEL,
        fg=algorithm_colors[algorithm],
        font=("Arial", 12, "bold")
    )

    total_label.pack(
        anchor="w",
        padx=18,
        pady=5
    )

    result_labels[algorithm] = (
        sequence_label,
        total_label
    )



# SIMULATION FUNCTION

def run_simulation():

    try:

        head = int(head_entry.get().strip())

        max_cylinder = int(
            max_entry.get().strip()
        )

        raw_queue = (
            queue_entry.get()
            .replace(",", " ")
            .split()
        )

        if not raw_queue:
            raise ValueError(
                "Request queue cannot be empty."
            )

        queue = [
            int(value) for value in raw_queue
        ]

        if head < 0 or max_cylinder < 0:
            raise ValueError(
                "Values cannot be negative."
            )

        if any(value < 0 for value in queue):
            raise ValueError(
                "Cylinder requests cannot be negative."
            )

        if max([head] + queue) > max_cylinder:
            raise ValueError(
                "Maximum cylinder must be at least "
                "the highest cylinder position."
            )

        # RUN ALGORITHMS

        results = [
            run_fcfs(head, queue),
            run_sstf(head, queue),
            run_scan(
                head,
                queue,
                max_cylinder=max_cylinder,
                direction=direction_var.get()
            )
        ]

        # UPDATE RESULTS

        for result in results:

            name = result["algorithm"]

            sequence = result["service_sequence"]

            total = result["total_movement"]

            color = algorithm_colors[name]

            summary_cards[name].config(
                text=str(total)
            )

            sequence_label, total_label = (
                result_labels[name]
            )

            sequence_label.config(
                text="SERVICE SEQUENCE: " +
                " -> ".join(
                    map(str, sequence)
                )
            )

            total_label.config(
                text=f"TOTAL HEAD MOVEMENT: {total} CYLINDERS",
                fg=color
            )


        # FIND BEST ALGORITHM

        best = min(
            results,
            key=lambda item: item["total_movement"]
        )

        best_label.config(
            text=(
                f"BEST PERFORMANCE: {best['algorithm']} "
                f"WITH {best['total_movement']} CYLINDERS"
            )
        )

        notebook.select(0)

    except ValueError as error:

        messagebox.showerror(
            "Invalid Input",
            str(error)
        )

    except Exception as error:

        messagebox.showerror(
            "Simulation Error",
            str(error)
        )


# START APPLICATION

root.mainloop()