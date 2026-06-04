import json
import os


def cargar(ruta):

    if not os.path.exists(ruta):

        with open(ruta, "w") as f:
            json.dump([], f)

    with open(ruta, "r") as f:

        return json.load(f)


def guardar(ruta, datos):

    with open(ruta, "w") as f:

        json.dump(datos, f, indent=4)