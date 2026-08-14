"""
Ejercicio 5 - Lanzamiento de un par de dados hasta obtener todas las
sumas posibles (2, 3, ..., 12) al menos una vez.

Se estima por simulacion el numero esperado de lanzamientos necesarios.
No existe una formula cerrada simple (a diferencia del problema clasico
del coleccionista de cupones, aqui las 11 sumas NO son equiprobables),
por lo que se recurre a simulacion.
"""

import random
import statistics

SUMAS_POSIBLES = 11  # sumas de 2 a 12


def simular_lanzamientos():
    vistos = set()
    lanzamientos = 0
    while len(vistos) < SUMAS_POSIBLES:
        d1 = random.randint(1, 6)
        d2 = random.randint(1, 6)
        vistos.add(d1 + d2)
        lanzamientos += 1
    return lanzamientos


def main():
    random.seed(99)
    N = 20_000

    resultados = [simular_lanzamientos() for _ in range(N)]

    media = statistics.mean(resultados)
    desv = statistics.stdev(resultados)

    print(f"Simulaciones realizadas: {N}")
    print(f"Numero esperado de lanzamientos (estimado): {media:.2f}")
    print(f"Desviacion estandar: {desv:.2f}")
    print(f"Minimo observado: {min(resultados)}   Maximo observado: {max(resultados)}")


if __name__ == "__main__":
    main()
