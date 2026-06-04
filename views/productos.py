import customtkinter as ctk
from tkinter import filedialog
from PIL import Image
import json
import os

DATA_FILE = "data/productos.json"


class Productos(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(
            fg_color="#020617"
        )

        self.productos = []

        self.imagen_path = None

        self.load_data()

        # =========================
        # 🏷️ TITLE
        # =========================
        title = ctk.CTkLabel(
            self,
            text="Productos",
            font=("Arial", 32, "bold")
        )

        title.pack(
            anchor="w",
            padx=30,
            pady=(20,10)
        )

        # =========================
        # 🔍 SEARCH
        # =========================
        self.search = ctk.CTkEntry(
            self,
            placeholder_text="Buscar producto...",
            height=40
        )

        self.search.pack(
            fill="x",
            padx=30,
            pady=(0,15)
        )

        self.search.bind(
            "<KeyRelease>",
            lambda e: self.render()
        )

        # =========================
        # 🧱 MAIN
        # =========================
        main = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        main.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # =========================
        # 📦 LEFT FORM
        # =========================
        left = ctk.CTkScrollableFrame(
            main,
            width=350,
            fg_color="#0f172a",
            corner_radius=20
        )

        left.pack(
            side="left",
            fill="y",
            padx=(0,15)
        )

        ctk.CTkLabel(
            left,
            text="Nuevo Producto",
            font=("Arial", 24, "bold")
        ).pack(
            pady=20
        )

        self.nombre = ctk.CTkEntry(
            left,
            placeholder_text="Nombre",
            height=38
        )

        self.nombre.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.precio = ctk.CTkEntry(
            left,
            placeholder_text="Precio",
            height=38
        )

        self.precio.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.stock = ctk.CTkEntry(
            left,
            placeholder_text="Stock",
            height=38
        )

        self.stock.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.marca = ctk.CTkEntry(
            left,
            placeholder_text="Marca",
            height=38
        )

        self.marca.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.talle = ctk.CTkEntry(
            left,
            placeholder_text="Talle",
            height=38
        )

        self.talle.pack(
            fill="x",
            padx=15,
            pady=5
        )

        # =========================
        # 🖼️ IMAGE BTN
        # =========================
        img_btn = ctk.CTkButton(
            left,
            text="Subir Imagen",
            height=40,
            fg_color="#334155",
            hover_color="#475569",
            command=self.cargar_imagen
        )

        img_btn.pack(
            fill="x",
            padx=15,
            pady=(15,8)
        )

        # =========================
        # 💾 SAVE BTN
        # =========================
        save_btn = ctk.CTkButton(
            left,
            text="Guardar Producto",
            height=42,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            command=self.guardar
        )

        save_btn.pack(
            fill="x",
            padx=15,
            pady=(5,20)
        )

        # =========================
        # 📋 RIGHT PRODUCTS
        # =========================
        self.scroll = ctk.CTkScrollableFrame(
            main,
            fg_color="transparent"
        )

        self.scroll.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.render()

    # =========================
    # 🖼️ CARGAR IMAGEN
    # =========================
    def cargar_imagen(self):

        self.imagen_path = filedialog.askopenfilename()

    # =========================
    # 💾 SAVE DATA
    # =========================
    def save_data(self):

        with open(DATA_FILE, "w") as f:

            json.dump(
                self.productos,
                f,
                indent=4
            )

    # =========================
    # 📥 LOAD DATA
    # =========================
    def load_data(self):

        if os.path.exists(DATA_FILE):

            with open(DATA_FILE, "r") as f:

                self.productos = json.load(f)

    # =========================
    # ➕ GUARDAR
    # =========================
    def guardar(self):

        data = {

            "nombre": self.nombre.get(),

            "precio": self.precio.get(),

            "stock": self.stock.get(),

            "marca": self.marca.get(),

            "talle": self.talle.get(),

            "imagen": self.imagen_path
        }

        self.productos.append(data)

        self.save_data()

        self.render()

    # =========================
    # ❌ ELIMINAR
    # =========================
    def eliminar(self, index):

        self.productos.pop(index)

        self.save_data()

        self.render()

    # =========================
    # 🎨 RENDER
    # =========================
    def render(self):

        for widget in self.scroll.winfo_children():

            widget.destroy()

        filtro = self.search.get().lower()

        for i, p in enumerate(self.productos):

            if filtro not in p["nombre"].lower():

                continue

            card = ctk.CTkFrame(
                self.scroll,
                fg_color="#0f172a",
                corner_radius=20
            )

            card.pack(
                fill="x",
                pady=10,
                padx=5
            )

            top = ctk.CTkFrame(
                card,
                fg_color="transparent"
            )

            top.pack(
                fill="x",
                padx=15,
                pady=15
            )

            # =========================
            # 🖼️ IMAGE
            # =========================
            if p["imagen"]:

                try:

                    image = Image.open(p["imagen"])

                    img = ctk.CTkImage(
                        light_image=image,
                        dark_image=image,
                        size=(80,80)
                    )

                    image_label = ctk.CTkLabel(
                        top,
                        image=img,
                        text=""
                    )

                    image_label.image = img

                    image_label.pack(
                        side="left",
                        padx=10
                    )

                except:
                    pass

            # =========================
            # 📄 INFO
            # =========================
            info = ctk.CTkFrame(
                top,
                fg_color="transparent"
            )

            info.pack(
                side="left",
                fill="both",
                expand=True
            )

            ctk.CTkLabel(
                info,
                text=p["nombre"],
                font=("Arial", 22, "bold")
            ).pack(anchor="w")

            ctk.CTkLabel(
                info,
                text=f"${p['precio']}",
                text_color="#38bdf8",
                font=("Arial", 18)
            ).pack(anchor="w")

            ctk.CTkLabel(
                info,
                text=f"Marca: {p['marca']} | Talle: {p['talle']}",
                text_color="#94a3b8"
            ).pack(anchor="w")

            # =========================
            # 📦 STOCK
            # =========================
            stock = int(p["stock"]) if p["stock"] else 0

            color = "#22c55e"

            if stock <= 5:

                color = "#ef4444"

            badge = ctk.CTkLabel(
                top,
                text=f"Stock: {stock}",
                fg_color=color,
                corner_radius=10,
                padx=10,
                pady=5
            )

            badge.pack(
                side="right",
                padx=10
            )

            # =========================
            # ❌ DELETE BTN
            # =========================
            delete_btn = ctk.CTkButton(
                card,
                text="Eliminar",
                width=100,
                fg_color="#dc2626",
                hover_color="#b91c1c",
                command=lambda i=i: self.eliminar(i)
            )

            delete_btn.pack(
                anchor="e",
                padx=15,
                pady=(0,15)
            )