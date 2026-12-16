# =====================================
# STYLE
# =====================================

from tkinter import ttk

BG = "#0F172A"
SIDEBAR = "#111C2E"
PANEL = "#1E293B"
PANEL2 = "#263548"
TEXT = "#E2E8F0"
MUTED = "#94A3B8"
ACCENT = "#60A5FA"
GREEN = "#4ADE80"
RED = "#FB923C"


def atur_style(root):

    root.configure(bg=BG)

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "TFrame",
        background=BG
    )

    style.configure(
        "TLabel",
        background=BG,
        foreground=TEXT
    )

    style.configure(
        "TButton",
        background=PANEL2,
        foreground=TEXT,
        padding=8,
        borderwidth=0
    )

    style.map(
        "TButton",
        background=[("active", ACCENT)],
        foreground=[("active", "white")]
    )

    style.configure(
        "TEntry",
        fieldbackground=PANEL,
        foreground=TEXT,
        insertcolor=TEXT
    )

    style.configure(
        "TCombobox",
        fieldbackground=PANEL,
        background=PANEL,
        foreground=TEXT
    )

    style.map(
        "TCombobox",
        fieldbackground=[("readonly", PANEL)],
        foreground=[("readonly", TEXT)]
    )

    style.configure(
        "Treeview",
        background=PANEL,
        foreground=TEXT,
        fieldbackground=PANEL,
        rowheight=32,
        borderwidth=0
    )

    style.configure(
        "Treeview.Heading",
        background=PANEL2,
        foreground=TEXT,
        font=("Segoe UI", 10, "bold")
    )

    style.map(
        "Treeview",
        background=[("selected", ACCENT)],
        foreground=[("selected", "white")]
    )

    # Style dropdown form modern
    style.configure(
        "Dark.TCombobox",
        fieldbackground=PANEL2,
        background=PANEL2,
        foreground=TEXT,
        arrowcolor=TEXT,
        padding=10
    )

    style.map(
        "Dark.TCombobox",
        fieldbackground=[("readonly", PANEL2)],
        foreground=[("readonly", TEXT)],
        selectbackground=[("readonly", PANEL2)],
        selectforeground=[("readonly", TEXT)]
    )

    # Style tombol simpan
    style.configure(
        "Save.TButton",
        background=ACCENT,
        foreground="white",
        padding=(18, 12),
        font=("Segoe UI", 10, "bold")
    )

    style.map(
        "Save.TButton",
        background=[("active", "#3B82F6")]
    )

    return style