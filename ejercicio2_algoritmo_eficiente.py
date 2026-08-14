"""
Ejercicio 2 - Algoritmo eficiente para generar X con
P(X=1)=0.30, P(X=2)=0.20, P(X=3)=0.35, P(X=4)=0.15

Idea de eficiencia: el metodo de la transformada inversa recorre los
valores comparando U contra probabilidades acumuladas. El numero
esperado de comparaciones se minimiza ordenando los valores de mayor a
menor probabilidad, para que los casos mas frecuentes se resuelvan en
la primera comparacion.

Orden usado (descendente por probabilidad): 3 (0.35), 1 (0.30), 2 (0.20), 4 (0.15)

    Generar U ~ Unif(0,1)
    Si U < 0.35            -> X = 3
    Si 0.35 <= U < 0.65    -> X = 1
    Si 0.65 <= U < 0.85    -> X = 2
    En otro caso           -> X = 4

Numero esperado de comparaciones con este orden:
  1*0.35 + 2*0.30 + 3*0.20 + 4*0.15 = 2.15
(el orden original 1,2,3,4 da 1*0.30+2*0.20+3*0.35+4*0.15 = 2.35 comparaciones esperadas)
"""

import random
from collections import Counter

VALORES = [3, 1, 2, 4]
PROBS = [0.35, 0.30, 0.20, 0.15]

acumuladas = []
acumulado = 0.0
for p in PROBS:
    acumulado += p
    acumuladas.append(acumulado)


def generar_X():
    u = random.random()
    for valor, cum in zip(VALORES, acumuladas):
        if u < cum:
            return valor
    return VALORES[-1]


def main():
    random.seed(1)
    N = 200_000
    muestras = [generar_X() for _ in range(N)]
    conteo = Counter(muestras)

    print("Verificacion empirica del algoritmo (N =", N, "simulaciones)")
    print(f"{'X':<5}{'P(X) teorica':<15}{'P(X) simulada':<15}")
    teorica = {1: 0.30, 2: 0.20, 3: 0.35, 4: 0.15}
    for v in sorted(teorica):
        print(f"{v:<5}{teorica[v]:<15.4f}{conteo[v]/N:<15.4f}")


if __name__ == "__main__":
    main()
