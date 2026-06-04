import customtkinter as ctk


class Sidebar(ctk.CTkFrame):

    def __init__(self, parent, show_frame):

        super().__init__(parent)

        self.show_frame = show_frame

        self.configure(
            width=260,
            fg_color="#0f172a",
            corner_radius=25
        )

        self.pack_propagate(False)

        # =========================
        # 🏷️ LOGO
        # =========================
        logo = ctk.CTkLabel(
            self,
            text="LOFRATOM",
            font=("Arial", 30, "bold")
        )

        logo.pack(
            pady=(35,5)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Sistema de Gestión",
            text_color="#94a3b8",
            font=("Arial", 14)
        )

        subtitle.pack(
            pady=(0,30)
        )

        # =========================
        # 📂 MENU
        # =========================
        self.menu_btn("🏠 Dashboard", "dashboard")
        self.menu_btn("📦 Productos", "productos")
        self.menu_btn("👥 Clientes", "clientes")
        self.menu_btn("🛒 Ventas", "ventas")

        # =========================
        # 🚪 LOGOUT
        # =========================
        logout = ctk.CTkButton(
            self,
            text="Cerrar sesión",
            height=45,
            corner_radius=14,
            fg_color="#dc2626",
            hover_color="#b91c1c"
        )

        logout.pack(
            side="bottom",
            fill="x",
            padx=20,
            pady=20
        )

    # =========================
    # 🔘 BUTTON
    # =========================
    def menu_btn(self, text, frame):

        btn = ctk.CTkButton(
            self,
            text=text,
            height=52,
            corner_radius=14,
            anchor="w",
            fg_color="transparent",
            hover_color="#1e293b",
            font=("Arial", 16),
            command=lambda: self.show_frame(frame)
        )

        btn.pack(
            fill="x",
            padx=15,
            pady=6
        )