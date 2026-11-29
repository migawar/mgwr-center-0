import tkinter as tk
from views.home_view import HomeView
from views.versions_view import VersionsView


class MGWRCenterApp:

  def __init__(self, root):
    self.root = root
    self.root.title("MGWR CENTER 0")
    self.root.geometry("850x520")
    self.root.minsize(700, 450)
    self.root.configure(bg="#121212")

    # Kleurenpalet
    self.bg_sidebar = "#18181b"
    self.bg_main = "#09090b"
    self.text_primary = "#f4f4f5"
    self.text_secondary = "#a1a1aa"
    self.accent = "#3b82f6"

    self.setup_ui()

  def setup_ui(self):
    # --- LINKER ZIJBALK ---
    self.sidebar = tk.Frame(self.root, bg=self.bg_sidebar, width=220)
    self.sidebar.pack(side="left", fill="y")
    self.sidebar.pack_propagate(False)

    logo_label = tk.Label(
        self.sidebar,
        text="MGWR CENTER 0",
        bg=self.bg_sidebar,
        fg=self.accent,
        font=("Segoe UI", 14, "bold"),
        pady=25,
    )
    logo_label.pack(fill="x")

    separator = tk.Frame(self.sidebar, bg="#27272a", height=1)
    separator.pack(fill="x", padx=15, pady=(0, 15))

    # Navigatieknoppen
    self.btn_home = tk.Button(
        self.sidebar,
        text="  Home",
        bg=self.bg_sidebar,
        fg=self.text_primary,
        font=("Segoe UI", 11, "bold"),
        bd=0,
        activebackground="#27272a",
        activeforeground="white",
        anchor="w",
        padx=20,
        pady=12,
        cursor="hand2",
        command=self.show_home,
    )
    self.btn_home.pack(fill="x", padx=10, pady=4)

    self.btn_versions = tk.Button(
        self.sidebar,
        text="  Versions",
        bg=self.bg_sidebar,
        fg=self.text_secondary,
        font=("Segoe UI", 11),
        bd=0,
        activebackground="#27272a",
        activeforeground="white",
        anchor="w",
        padx=20,
        pady=12,
        cursor="hand2",
        command=self.show_versions,
    )
    self.btn_versions.pack(fill="x", padx=10, pady=4)

    footer_label = tk.Label(
        self.sidebar,
        text="Current build: v0.1.0",
        bg=self.bg_sidebar,
        fg="#52525b",
        font=("Segoe UI", 9),
    )
    footer_label.pack(side="bottom", pady=15)

    # --- RECHTER HOOFDSCHERM ---
    self.main_area = tk.Frame(self.root, bg=self.bg_main)
    self.main_area.pack(side="right", fill="both", expand=True)

    self.show_home()

  def clear_main_area(self):
    for widget in self.main_area.winfo_children():
      widget.destroy()

  def update_nav_style(self, active_tab):
    if active_tab == "home":
      self.btn_home.configure(
          bg="#27272a", fg=self.text_primary, font=("Segoe UI", 11, "bold")
      )
      self.btn_versions.configure(
          bg=self.bg_sidebar, fg=self.text_secondary, font=("Segoe UI", 11)
      )
    elif active_tab == "versions":
      self.btn_versions.configure(
          bg="#27272a", fg=self.text_primary, font=("Segoe UI", 11, "bold")
      )
      self.btn_home.configure(
          bg=self.bg_sidebar, fg=self.text_secondary, font=("Segoe UI", 11)
      )

  def show_home(self):
    self.clear_main_area()
    self.update_nav_style("home")
    HomeView(self.main_area, self).pack(fill="both", expand=True)

  def show_versions(self):
    self.clear_main_area()
    self.update_nav_style("versions")
    VersionsView(self.main_area).pack(fill="both", expand=True)