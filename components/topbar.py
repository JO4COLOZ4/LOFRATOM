import customtkinter as ctk
from datetime import datetime


class Topbar(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            height=80,
            corner_radius=20,
            fg_color="#0f172a"
        )

        self.pack_propagate(False)
        self.configure(width=1000)

        # =========================
        # 🔍 SEARCH
        # =========================
        self.search = ctk.CTkEntry(
            self,
            placeholder_text="Buscar...",
            width=300,
            height=42,
            corner_radius=14,
            border_width=0,
            fg_color="#1e293b"
        )

        self.search.pack(
            side="left",
            padx=25
        )

        # =========================
        # 🕒 CLOCK
        # =========================
        self.clock = ctk.CTkLabel(
            self,
            text="",
            font=("Arial", 16),
            text_color="#94a3b8"
        )

        self.clock.pack(
            side="right",
            padx=25
        )

        self.update_clock()

        # =========================
        # 🔔 NOTIFICATION
        # =========================
        self.notification = ctk.CTkButton(
            self,
            text="🔔",
            width=45,
            height=45,
            corner_radius=14,
            fg_color="#1e293b",
            hover_color="#334155"
        )

        self.notification.pack(
            side="right",
            padx=10
        )

        # =========================
        # 👤 USER
        # =========================
        self.user = ctk.CTkButton(
            self,
            text="Admin",
            width=100,
            height=45,
            corner_radius=14,
            fg_color="#2563eb",
            hover_color="#1d4ed8"
        )

        self.user.pack(
            side="right",
            padx=10
        )

    # =========================
    # 🕒 UPDATE CLOCK
    # =========================
    def update_clock(self):

        now = datetime.now().strftime("%H:%M:%S")

        self.clock.configure(
            text=now
        )

        self.after(
            1000,
            self.update_clock
        )