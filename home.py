import customtkinter as ctk

from views.dashboard import Dashboard
from views.productos import Productos
from views.clientes import Clientes
from views.ventas import Ventas
from views.login import Login

from components.sidebar import Sidebar
from components.topbar import Topbar

ctk.set_appearance_mode("dark")


class App(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("LOFRATOM")

        self.geometry("1600x900")

        self.minsize(1400, 800)

        self.configure(
            fg_color="#020617"
        )

        # LOGIN
        self.login_frame = Login(
            self,
            self
        )

        self.login_frame.pack(
            fill="both",
            expand=True
        )

    # =========================
    # 🚀 SHOW SYSTEM
    # =========================
    def show_system(self):

        self.login_frame.destroy()

        # =========================
        # 🧱 MAIN CONTAINER
        # =========================
        container = ctk.CTkFrame(
            self,
            fg_color="#020617"
        )

        container.pack(
            fill="both",
            expand=True
        )

        # =========================
        # 📂 SIDEBAR
        # =========================
        sidebar = Sidebar(
            container,
            self.show_frame
        )

        sidebar.pack(
            side="left",
            fill="y",
            padx=15,
            pady=15
        )

        # =========================
        # 📄 RIGHT SIDE
        # =========================
        right = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        right.pack(
            side="left",
            fill="both",
            expand=True
        )

        # =========================
        # 🔝 TOPBAR
        # =========================
        topbar = Topbar(right)

        topbar.pack(
            fill="x",
            padx=20,
            pady=20
        )

        # =========================
        # 📄 CONTENT
        # =========================
        self.content = ctk.CTkFrame(
            right,
            fg_color="transparent"
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0,20)
        )

        # FRAME ACTUAL
        self.current_frame = None

        # ABRIR DASHBOARD
        self.show_frame("dashboard")

    # =========================
    # 🔄 SHOW FRAME
    # =========================
    def show_frame(self, name):

        # ELIMINAR FRAME ACTUAL
        if self.current_frame is not None:

            self.current_frame.destroy()

        # =========================
        # CREAR NUEVA VISTA
        # =========================
        if name == "dashboard":

            self.current_frame = Dashboard(self.content)

        elif name == "productos":

            self.current_frame = Productos(self.content)

        elif name == "clientes":

            self.current_frame = Clientes(self.content)

        elif name == "ventas":

            self.current_frame = Ventas(self.content)

        # =========================
        # MOSTRAR
        # =========================
        self.current_frame.pack(
            fill="both",
            expand=True
        )


# =========================
# 🚀 START
# =========================
if __name__ == "__main__":

    app = App()

    app.mainloop()