import customtkinter as ctk

class Card(ctk.CTkFrame):
    def __init__(self, parent, titulo, valor):
        super().__init__(parent, corner_radius=15)

        self.configure(fg_color="#111827")

        ctk.CTkLabel(
            self,
            text=titulo,
            text_color="gray"
        ).pack(pady=(15,5))

        ctk.CTkLabel(
            self,
            text=str(valor),
            font=("Arial", 28, "bold")
        ).pack(pady=(0,15))