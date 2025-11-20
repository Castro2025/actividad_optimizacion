# DOCUMENTACIÓN – Optimización de Código

## 1. Introducción
En esta actividad me enfoqué en revisar y optimizar un programa en Python que calcula los números primos entre 1 y 100000.
El código original era bastante lento, porque usaba un método muy básico: probaba todos los divisores posibles de cada número, lo que hacía que tardara más de 30 segundos en terminar.

Para mejorar su rendimiento apliqué varias optimizaciones:

- Reducir el rango de búsqueda hasta la raíz cuadrada.
- Usar list comprehensions para agilizar la creación de listas.
- Implementar una Criba de Eratóstenes con NumPy.
- Comparar tiempos y analizar el rendimiento usando cProfile.

---

## 2. Código original
El código inicial revisaba todos los divisores desde 2 hasta n−1, lo cual es muy costoso computacionalmente.

Resultados del código sin optimizar:
- Primos encontrados: 9592
- Tiempo de ejecución: 32.4003 segundos

---

## 3. Código optimizado

Apliqué dos técnicas principales para acelerar el programa:

Metodo con raíz cuadrada (sqrt):
- Reduce enormemente la cantidad de divisiones.
- Evita revisar divisores pares innecesarios.
- Usa list comprehensions para mayor velocidad.

Metodo con NumPy (Criba de Eratóstenes):
- Trabaja de forma vectorizada.
- Ideal para rangos grandes.

Resultados obtenidos:

Metodo | Tiempo (s) | Primos
sqrt   | 0.0623     | 9592
numpy  | 0.2216     | 9592

Ambos métodos son muchísimo más rápidos que el original.

---

## 4. Archivo de profiling (cProfile)
Generé el archivo profiling_optimizado.txt para identificar qué funciones consumen más tiempo.

Funciones más pesadas:
1. criba_numpy -> ~0.210 s
2. lista_primos_sqrt -> ~0.105 s
3. es_primo_sqrt -> ~0.092 s

Estas tres funciones representan el trabajo principal del algoritmo.

---

## 5. Gráfica comparativa
Con graficas.py generé el archivo comparativa_tiempos.png, donde se observa la diferencia entre los métodos.

Lo que muestra la gráfica:
- El método sqrt fue el más rápido en mi equipo.
- NumPy quedó un poco atrás (esto depende del hardware).
- Ambos superan enormemente al código original.

---

## 6. Conclusiones
- La optimización más importante fue reducir la búsqueda a la raíz cuadrada.
- NumPy es rápido, pero su rendimiento depende del procesador y el sistema.
- El profiling permitió identificar qué funciones cargaban con todo el trabajo.
- El código final resultó más rápido, más limpio y escalable.

---

## 7. Recomendaciones
- Para rangos enormes (un millón o más), conviene usar solo la Criba de Eratóstenes.
- Para aún más velocidad, probar numba, PyPy o Cython.
- Usar siempre herramientas de profiling al optimizar código.

---

## 8. Archivos generados en esta actividad
- codigo_original.py
- codigo_optimizado.py
- tiempos.txt
- profiling_optimizado.txt
- comparativa_tiempos.png
- graficas.py
- DOCUMENTACION.md
- README.md

---

Fin del documento.
