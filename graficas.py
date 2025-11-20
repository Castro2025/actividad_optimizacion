import matplotlib.pyplot as plt

def leer_tiempos():
    tiempos = {}
    with open("tiempos.txt", "r") as archivo:
        for linea in archivo:
            if "=" in linea:
                clave, valor = linea.strip().split("=")
                if valor == "None":
                    tiempos[clave] = None
                else:
                    tiempos[clave] = float(valor)
    return tiempos

def generar_grafica(tiempos):
    etiquetas = []
    valores = []

    for clave in tiempos:
        if tiempos[clave] is not None:
            etiquetas.append(clave)
            valores.append(tiempos[clave])

    plt.figure(figsize=(6,4))
    plt.bar(etiquetas, valores)
    plt.title("Comparación de tiempos")
    plt.ylabel("Tiempo (s)")

    print("Guardando imagen en comparativa_tiempos.png...")
    plt.savefig("comparativa_tiempos.png")
    print("Imagen guardada.")

if __name__ == "__main__":
    print("Leyendo tiempos...")
    tiempos = leer_tiempos()
    print("Tiempos leídos:", tiempos)
    generar_grafica(tiempos)
    print("Proceso completado.")
