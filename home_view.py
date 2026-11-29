import tkinter as tk


class HomeView(tk.Frame):

  def __init__(self, parent, controller):
    super().__init__(parent, bg="#09090b", padx=40, pady=40)
    self.controller = controller

    # Welkomsttitel
    title = tk.Label(
        self,
        text="Welcome to MGWR CENTER 0",
        bg="#09090b",
        fg="#f4f4f5",
        font=("Segoe UI", 22, "bold"),
    )
    title.pack(anchor="w")

    subtitle = tk.Label(
        self,
        text="Your central hub for software management and updates.",
        bg="#09090b",
        fg="#a1a1aa",
        font=("Segoe UI", 11),
        pady=5,
    )
    subtitle.pack(anchor="w", pady=(0, 30))

    # Statuskaart
    card = tk.Frame(
        self,
        bg="#1f1f23",
        padx=25,
        pady=25,
        highlightbackground="#27272a",
        highlightthickness=1,
    )
    card.pack(fill="x", pady=10)

    card_title = tk.Label(
        card,
        text="System Status",
        bg="#1f1f23",
        fg="#f4f4f5",
        font=("Segoe UI", 14, "bold"),
    )
    card_title.pack(anchor="w")

    card_desc = tk.Label(
        card,
        text=(
            "All services are operational. Navigate to the 'Versions' tab on"
            " the left to check for the latest releases on GitHub."
        ),
        bg="#1f1f23",
        fg="#a1a1aa",
        font=("Segoe UI", 10),
        wraplength=500,
        justify="left",
        pady=10,
    )
    card_desc.pack(anchor="w")

    quick_btn = tk.Button(
        card,
        text="Check for Updates →",
        bg="#3b82f6",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        bd=0,
        padx=15,
        pady=8,
        cursor="hand2",
        activebackground="#2563eb",
        activeforeground="white",
        command=self.controller.show_versions,
    )
    quick_btn.pack(anchor="w", pady=(5, 0))