import customtkinter as ctk

from utils.database import cargar, guardar


class Clientes(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(fg_color="#0f172a")

        self.clientes = cargar("data/clientes.json")

        # =========================
        # 🏷️ HEADER
        # =========================
        title = ctk.CTkLabel(
            self,
            text="Clientes",
            font=("Arial", 38, "bold")
        )

        title.pack(
            anchor="w",
            padx=30,
            pady=(30, 5)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Administrá tus clientes",
            font=("Arial", 16),
            text_color="#94a3b8"
        )

        subtitle.pack(
            anchor="w",
            padx=30
        )

        # =========================
        # 📦 CONTENT
        # =========================
        content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=30
        )

        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, weight=2)

        # =========================
        # 📝 FORM
        # =========================
        form = ctk.CTkFrame(
            content,
            fg_color="#1e293b",
            corner_radius=20
        )

        form.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 20)
        )

        ctk.CTkLabel(
            form,
            text="Nuevo Cliente",
            font=("Arial", 24, "bold")
        ).pack(pady=25)

        self.nombre = ctk.CTkEntry(
            form,
            placeholder_text="Nombre",
            height=45
        )

        self.nombre.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.telefono = ctk.CTkEntry(
            form,
            placeholder_text="Teléfono",
            height=45
        )

        self.telefono.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.email = ctk.CTkEntry(
            form,
            placeholder_text="Email",
            height=45
        )

        self.email.pack(
            fill="x",
            padx=20,
            pady=10
        )

        btn = ctk.CTkButton(
            form,
            text="Guardar Cliente",
            height=50,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            corner_radius=14,
            command=self.guardar_cliente
        )

        btn.pack(
            fill="x",
            padx=20,
            pady=20
        )

        # =========================
        # 📋 LISTA
        # =========================
        self.scroll = ctk.CTkScrollableFrame(
            content,
            fg_color="#1e293b",
            corner_radius=20
        )

        self.scroll.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.render()

    # =========================
    # 💾 GUARDAR
    # =========================
    def guardar_cliente(self):

        cliente = {
            "nombre": self.nombre.get(),
            "telefono": self.telefono.get(),
            "email": self.email.get()
        }

        self.clientes.append(cliente)

        guardar(
            "data/clientes.json",
            self.clientes
        )

        self.render()

    # =========================
    # ❌ ELIMINAR
    # =========================
    def eliminar(self, index):

        self.clientes.pop(index)

        guardar(
            "data/clientes.json",
            self.clientes
        )

        self.render()

    # =========================
    # 🎨 RENDER
    # =========================
    def render(self):

        for w in self.scroll.winfo_children():

            w.destroy()

        for i, c in enumerate(self.clientes):

            card = ctk.CTkFrame(
                self.scroll,
                fg_color="#0f172a",
                corner_radius=18
            )

            card.pack(
                fill="x",
                padx=20,
                pady=10
            )

            ctk.CTkLabel(
                card,
                text=c["nombre"],
                font=("Arial", 22, "bold")
            ).pack(anchor="w", padx=20, pady=(15, 0))

            ctk.CTkLabel(
                card,
                text=c["email"],
                text_color="#94a3b8"
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text=c["telefono"],
                text_color="#94a3b8"
            ).pack(anchor="w", padx=20)

            btn = ctk.CTkButton(
                card,
                text="Eliminar",
                width=110,
                fg_color="#dc2626",
                hover_color="#b91c1c",
                command=lambda i=i: self.eliminar(i)
            )

            btn.pack(
                anchor="e",
                padx=20,
                pady=15
            )