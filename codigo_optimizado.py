import time
import math

# Versión optimizada 1: usando raíz cuadrada (sqrt)

def es_primo_sqrt(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    limite = int(math.isqrt(n))
    for i in range(3, limite + 1, 2):
        if n % i == 0:
            return False
    return True


def lista_primos_sqrt(max_n):
    primos = [2] if max_n >= 2 else []
    primos += [n for n in range(3, max_n + 1, 2) if es_primo_sqrt(n)]
    return primos


# Versión optimizada 2: Criba de Eratóstenes con NumPy

def criba_numpy(max_n):
    try:
        import numpy as np
    except ImportError:
        print("NumPy no está instalado. Instálalo con: pip install numpy")
        return None

    if max_n < 2:
        return []

    sieve = np.ones(max_n + 1, dtype=bool)
    sieve[:2] = False

    limite = int(math.sqrt(max_n))
    for i in range(2, limite + 1):
        if sieve[i]:
            sieve[i * i : max_n + 1 : i] = False

    return np.nonzero(sieve)[0].tolist()


# Bloque principal

if __name__ == "__main__":
    max_n = 100000

    # Tiempo versión sqrt
    t0 = time.time()
    primos_sqrt = lista_primos_sqrt(max_n)
    t1 = time.time()
    tiempo_sqrt = t1 - t0
    print(f"[sqrt] Primos: {len(primos_sqrt)}  Tiempo: {tiempo_sqrt:.4f} s")

    # Tiempo versión NumPy
    try:
        t0 = time.time()
        primos_numpy = criba_numpy(max_n)
        t1 = time.time()
        tiempo_numpy = t1 - t0
        print(f"[NumPy] Primos: {len(primos_numpy)}  Tiempo: {tiempo_numpy:.4f} s")
    except:
        tiempo_numpy = None

    # Guardar los tiempos en tiempos.txt
    with open("tiempos.txt", "w") as archivo:
        archivo.write(f"sqrt={tiempo_sqrt}\n")
        archivo.write(f"numpy={tiempo_numpy}\n")
