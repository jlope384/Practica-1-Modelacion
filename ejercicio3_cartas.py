"""
Ejercicio 3 - Problema de los "aciertos" (matching problem)

Una baraja de 100 cartas numeradas 1..100 se mezcla. Ocurre un
"acierto" cuando la carta i sale en la posicion i. Se estima por
simulacion la esperanza y varianza del numero total de aciertos N,
y se comparan con los valores exactos.

Valores exactos conocidos (teoria de permutaciones aleatorias):
    E[N] = 1                para cualquier n
    Var(N) = 1               para todo n >= 2
"""

import random
import statistics

N_CARTAS = 100


def simular_aciertos(n=N_CARTAS):
    permutacion = list(range(1, n + 1))
    random.shuffle(permutacion)
    return sum(1 for posicion, carta in enumerate(permutacion, start=1) if carta == posicion)


def main():
    random.seed(7)
    N_SIMULACIONES = 10_000

    resultados = [simular_aciertos() for _ in range(N_SIMULACIONES)]

    media_sim = statistics.mean(resultados)
    var_sim = statistics.variance(resultados)  # varianza muestral (insesgada)

    print(f"Simulaciones realizadas: {N_SIMULACIONES}")
    print(f"Esperanza estimada de N:  {media_sim:.4f}   (valor exacto: 1)")
    print(f"Varianza estimada de N:   {var_sim:.4f}   (valor exacto: 1)")
    print(f"Minimo observado: {min(resultados)}  Maximo observado: {max(resultados)}")


if __name__ == "__main__":
    main()
