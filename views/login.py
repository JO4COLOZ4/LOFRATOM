import customtkinter as ctk


class Login(ctk.CTkFrame):

    def __init__(self, parent, app):

        super().__init__(parent)

        self.app = app

        self.configure(fg_color="#020617")

        # =========================
        # 🧱 CONTAINER
        # =========================
        container = ctk.CTkFrame(
            self,
            width=420,
            height=500,
            corner_radius=25,
            fg_color="#0f172a"
        )

        container.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        # =========================
        # 🏷️ TITLE
        # =========================
        title = ctk.CTkLabel(
            container,
            text="LOFRATOM",
            font=("Arial", 36, "bold")
        )

        title.pack(pady=(40, 10))

        subtitle = ctk.CTkLabel(
            container,
            text="Sistema de Gestión",
            text_color="#94a3b8",
            font=("Arial", 16)
        )

        subtitle.pack(pady=(0, 30))

        # =========================
        # 👤 USER
        # =========================
        self.user = ctk.CTkEntry(
            container,
            placeholder_text="Usuario",
            height=50,
            corner_radius=14
        )

        self.user.pack(
            fill="x",
            padx=35,
            pady=10
        )

        # =========================
        # 🔒 PASS
        # =========================
        self.password = ctk.CTkEntry(
            container,
            placeholder_text="Contraseña",
            show="•",
            height=50,
            corner_radius=14
        )

        self.password.pack(
            fill="x",
            padx=35,
            pady=10
        )

        # =========================
        # ⚠️ ERROR
        # =========================
        self.error = ctk.CTkLabel(
            container,
            text="",
            text_color="#ef4444"
        )

        self.error.pack(pady=5)

        # =========================
        # 🚀 LOGIN BTN
        # =========================
        login_btn = ctk.CTkButton(
            container,
            text="Iniciar Sesión",
            height=52,
            corner_radius=14,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            font=("Arial", 16, "bold"),
            command=self.login
        )

        login_btn.pack(
            fill="x",
            padx=35,
            pady=25
        )

    # =========================
    # 🔐 LOGIN
    # =========================
    def login(self):

        user = self.user.get()
        password = self.password.get()

        # LOGIN SIMPLE
        if user == "admin" and password == "1234":

            self.app.show_system()

        else:

            self.error.configure(
                text="Usuario o contraseña incorrectos"
            )