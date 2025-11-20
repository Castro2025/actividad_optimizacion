import time

def es_primo_naive(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def lista_primos_hasta(max_n):
    primos = []
    for num in range(1, max_n + 1):
        if es_primo_naive(num):
            primos.append(num)
    return primos

if __name__ == "__main__":
    max_n = 100000  # número máximo a comprobar
    t0 = time.time()
    primos = lista_primos_hasta(max_n)
    t1 = time.time()

    tiempo = t1 - t0

    print(f"Número de primos encontrados: {len(primos)}")
    print(f"Tiempo de ejecución: {tiempo:.4f} segundos")
