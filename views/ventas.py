import customtkinter as ctk

from utils.database import cargar, guardar


class Ventas(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(fg_color="#0f172a")

        self.productos = cargar("data/productos.json")
        self.clientes = cargar("data/clientes.json")
        self.ventas = cargar("data/ventas.json")

        # =========================
        # 🏷️ HEADER
        # =========================
        title = ctk.CTkLabel(
            self,
            text="Ventas",
            font=("Arial", 38, "bold")
        )

        title.pack(
            anchor="w",
            padx=30,
            pady=(30, 5)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Gestioná las ventas del sistema",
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
            text="Nueva Venta",
            font=("Arial", 24, "bold")
        ).pack(pady=25)

        # CLIENTE
        clientes_nombres = []

        for c in self.clientes:
            clientes_nombres.append(c["nombre"])

        self.cliente = ctk.CTkComboBox(
            form,
            values=clientes_nombres,
            height=45
        )

        self.cliente.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # PRODUCTO
        productos_nombres = []

        for p in self.productos:
            productos_nombres.append(p["nombre"])

        self.producto = ctk.CTkComboBox(
            form,
            values=productos_nombres,
            height=45
        )

        self.producto.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # CANTIDAD
        self.cantidad = ctk.CTkEntry(
            form,
            placeholder_text="Cantidad",
            height=45
        )

        self.cantidad.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # BOTON
        btn = ctk.CTkButton(
            form,
            text="Registrar Venta",
            height=50,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            corner_radius=14,
            command=self.registrar_venta
        )

        btn.pack(
            fill="x",
            padx=20,
            pady=20
        )

        # =========================
        # 📋 HISTORIAL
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
    # 💾 REGISTRAR
    # =========================
    def registrar_venta(self):

        producto_nombre = self.producto.get()

        cantidad = int(self.cantidad.get())

        precio = 0

        for p in self.productos:

            if p["nombre"] == producto_nombre:

                precio = int(p["precio"])

                p["stock"] = str(
                    int(p["stock"]) - cantidad
                )

        total = precio * cantidad

        venta = {
            "cliente": self.cliente.get(),
            "producto": producto_nombre,
            "cantidad": cantidad,
            "total": total
        }

        self.ventas.append(venta)

        guardar("data/ventas.json", self.ventas)
        guardar("data/productos.json", self.productos)

        self.render()

    # =========================
    # 🎨 RENDER
    # =========================
    def render(self):

        for w in self.scroll.winfo_children():

            w.destroy()

        for v in self.ventas:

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
                text=v["cliente"],
                font=("Arial", 22, "bold")
            ).pack(anchor="w", padx=20, pady=(15, 0))

            ctk.CTkLabel(
                card,
                text=v["producto"],
                font=("Arial", 18)
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text=f"Cantidad: {v['cantidad']}",
                text_color="#94a3b8"
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text=f"Total: ${v['total']}",
                font=("Arial", 20, "bold"),
                text_color="#3b82f6"
            ).pack(anchor="w", padx=20, pady=(0, 15))