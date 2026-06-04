import customtkinter as ctk


class Dashboard(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(
            fg_color="#020617"
        )

        # =========================
        # 🏷️ TITLE
        # =========================
        title = ctk.CTkLabel(
            self,
            text="Dashboard",
            font=("Arial", 42, "bold")
        )

        title.pack(
            anchor="w",
            padx=30,
            pady=(30,10)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Bienvenido al sistema de gestión",
            text_color="#94a3b8",
            font=("Arial", 16)
        )

        subtitle.pack(
            anchor="w",
            padx=30,
            pady=(0,25)
        )

        # =========================
        # 📊 CARDS
        # =========================
        cards = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        cards.pack(
            fill="x",
            padx=20
        )

        cards.grid_columnconfigure((0,1,2,3), weight=1)

        self.card(cards, "📦 Productos", "128", "#2563eb", 0)
        self.card(cards, "👥 Clientes", "54", "#7c3aed", 1)
        self.card(cards, "🛒 Ventas", "302", "#059669", 2)
        self.card(cards, "💰 Ganancias", "$1.2M", "#ea580c", 3)

        # =========================
        # 📈 CONTENT
        # =========================
        content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=30
        )

        left = ctk.CTkFrame(
            content,
            fg_color="#0f172a",
            corner_radius=22
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0,10)
        )

        right = ctk.CTkFrame(
            content,
            fg_color="#0f172a",
            width=350,
            corner_radius=22
        )

        right.pack(
            side="left",
            fill="y"
        )

        right.pack_propagate(False)

        # =========================
        # 📈 GRAPH FAKE
        # =========================
        ctk.CTkLabel(
            left,
            text="📈 Rendimiento",
            font=("Arial", 26, "bold")
        ).pack(
            anchor="w",
            padx=25,
            pady=20
        )

        graph = ctk.CTkFrame(
            left,
            fg_color="#1e293b",
            corner_radius=18,
            height=350
        )

        graph.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0,20)
        )

        # =========================
        # ⚠️ STOCK
        # =========================
        ctk.CTkLabel(
            right,
            text="⚠️ Stock Bajo",
            font=("Arial", 24, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        productos = [

            ("Buzo Fratom", 2),
            ("Remera Oversize", 4),
            ("Cargo Black", 1)
        ]

        for nombre, stock in productos:

            item = ctk.CTkFrame(
                right,
                fg_color="#1e293b",
                corner_radius=16
            )

            item.pack(
                fill="x",
                padx=15,
                pady=8
            )

            ctk.CTkLabel(
                item,
                text=nombre,
                font=("Arial", 18, "bold")
            ).pack(
                anchor="w",
                padx=15,
                pady=(10,0)
            )

            ctk.CTkLabel(
                item,
                text=f"Stock restante: {stock}",
                text_color="#ef4444"
            ).pack(
                anchor="w",
                padx=15,
                pady=(0,10)
            )

    # =========================
    # 🧩 CARD
    # =========================
    def card(self, parent, title, value, color, column):

        card = ctk.CTkFrame(
            parent,
            fg_color="#0f172a",
            corner_radius=22,
            height=140
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=10
        )

        line = ctk.CTkFrame(
            card,
            width=8,
            fg_color=color,
            corner_radius=20
        )

        line.pack(
            side="left",
            fill="y",
            padx=(0,15)
        )

        info = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        info.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=20
        )

        ctk.CTkLabel(
            info,
            text=title,
            font=("Arial", 18),
            text_color="#94a3b8"
        ).pack(anchor="w")

        ctk.CTkLabel(
            info,
            text=value,
            font=("Arial", 34, "bold")
        ).pack(
            anchor="w",
            pady=10
        )