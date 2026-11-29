import tkinter as tk
import webbrowser


class VersionsView(tk.Frame):

  def __init__(self, parent):
    super().__init__(parent, bg="#09090b", padx=40, pady=40)

    # Titel
    title = tk.Label(
        self,
        text="Versions & Downloads",
        bg="#09090b",
        fg="#f4f4f5",
        font=("Segoe UI", 22, "bold"),
    )
    title.pack(anchor="w")

    subtitle = tk.Label(
        self,
        text="Download the latest builds directly from our official GitHub page.",
        bg="#09090b",
        fg="#a1a1aa",
        font=("Segoe UI", 11),
        pady=5,
    )
    subtitle.pack(anchor="w", pady=(0, 30))

    # Downloadkaart
    card = tk.Frame(
        self,
        bg="#1f1f23",
        padx=25,
        pady=25,
        highlightbackground="#27272a",
        highlightthickness=1,
    )
    card.pack(fill="x", pady=10)

    v_title = tk.Label(
        card,
        text="Latest Release (GitHub)",
        bg="#1f1f23",
        fg="#f4f4f5",
        font=("Segoe UI", 14, "bold"),
    )
    v_title.pack(anchor="w")

    url_label = tk.Label(
        card,
        text="Repository: https://github.com/migwar/mgwr-center-0/releases",
        bg="#1f1f23",
        fg="#3b82f6",
        font=("Segoe UI", 10),
        pady=8,
    )
    url_label.pack(anchor="w")

    desc = tk.Label(
        card,
        text=(
            "Click the button below to open your web browser and download the"
            " newest release of MGWR CENTER 0 directly."
        ),
        bg="#1f1f23",
        fg="#a1a1aa",
        font=("Segoe UI", 10),
        wraplength=500,
        justify="left",
        pady=5,
    )
    desc.pack(anchor="w", pady=(0, 15))

    download_btn = tk.Button(
        card,
        text="Download Latest Version on GitHub",
        bg="#3b82f6",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        bd=0,
        padx=20,
        pady=10,
        cursor="hand2",
        activebackground="#2563eb",
        activeforeground="white",
        command=self.open_github,
    )
    download_btn.pack(anchor="w")

  def open_github(self):
    # Opent direct de 'latest release' pagina op GitHub
    webbrowser.open("https://github.com/migwar/mgwr-center-0/releases/latest")