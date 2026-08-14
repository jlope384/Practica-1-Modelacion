"""
Ejercicio 9 - Aproximacion de integrales por simulacion (Monte Carlo)

Metodos usados:
  - Intervalo finito [a,b]: X ~ Unif(a,b),  integral ~ (b-a) * promedio(f(X))
  - Intervalo infinito [0,inf): sustitucion y = 1/(1+x)  =>  x = (1-y)/y,
    dx = dy/y^2, y en (0,1):
        integral_0^inf f(x) dx = integral_0^1 f((1-y)/y) / y^2  dy
  - Intervalo (-inf,inf) de una funcion par: 2 * integral en [0, inf)
  - Integral doble en region infinita e^-(x+y) con y<x (integral 9): se
    reconoce como P(Y < X) con X, Y exponenciales(1) independientes, y se
    estima generando pares de exponenciales.

Como referencia de "valor exacto" para las integrales sin forma cerrada
elemental se usa integracion numerica de alta precision (regla de Simpson).
"""

import random
import math

random.seed(2026)
N = 300_000


# ---------- Monte Carlo ----------

def monte_carlo_uniforme(f, a, b, n=N):
    total = 0.0
    for _ in range(n):
        x = random.uniform(a, b)
        total += f(x)
    return (b - a) * total / n


def monte_carlo_infinito_positivo(f, n=N):
    total = 0.0
    for _ in range(n):
        y = random.uniform(0, 1)
        x = (1 - y) / y
        total += f(x) / (y * y)
    return total / n


# ---------- Referencia numerica (Simpson) ----------

def simpson(f, a, b, n=20000):
    if n % 2 == 1:
        n += 1
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        x = a + i * h
        total += (4 if i % 2 else 2) * f(x)
    return total * h / 3


def simpson_2d(f, ax, bx, ay, by, n=400):
    def interior(x):
        return simpson(lambda y: f(x, y), ay, by, n)
    return simpson(interior, ax, bx, n)


def main():
    resultados = []

    # 3. Integral_0^1 exp(e^x) dx
    f3 = lambda x: math.exp(math.exp(x))
    I3 = monte_carlo_uniforme(f3, 0, 1)
    I3_ref = simpson(f3, 0, 1)
    resultados.append(("3. Int_0^1 exp(e^x) dx", I3, I3_ref))

    # 4. Integral_0^1 (1-x^2)^(3/2) dx   (exacto: 3*pi/16)
    f4 = lambda x: (1 - x**2) ** 1.5
    I4 = monte_carlo_uniforme(f4, 0, 1)
    I4_exacto = 3 * math.pi / 16
    resultados.append(("4. Int_0^1 (1-x^2)^(3/2) dx", I4, I4_exacto))

    # 5. Integral_-2^2 e^(x+x^2) dx
    f5 = lambda x: math.exp(x + x**2)
    I5 = monte_carlo_uniforme(f5, -2, 2)
    I5_ref = simpson(f5, -2, 2)
    resultados.append(("5. Int_-2^2 e^(x+x^2) dx", I5, I5_ref))

    # 6. Integral_0^inf x(1+x^2)^-2 dx   (exacto: 1/2)
    f6 = lambda x: x * (1 + x**2) ** -2
    I6 = monte_carlo_infinito_positivo(f6)
    I6_exacto = 0.5
    resultados.append(("6. Int_0^inf x(1+x^2)^-2 dx", I6, I6_exacto))

    # 7. Integral_-inf^inf e^(-x^2) dx = sqrt(pi)  (funcion par)
    f7 = lambda x: math.exp(-x**2)
    I7 = 2 * monte_carlo_infinito_positivo(f7)
    I7_exacto = math.sqrt(math.pi)
    resultados.append(("7. Int_-inf^inf e^(-x^2) dx", I7, I7_exacto))

    # 8. Integral doble [0,1]x[0,1] e^((x+y)^2) dy dx
    f8 = lambda x, y: math.exp((x + y) ** 2)
    total8 = 0.0
    for _ in range(N):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        total8 += f8(x, y)
    I8 = total8 / N
    I8_ref = simpson_2d(f8, 0, 1, 0, 1)
    resultados.append(("8. Int_0^1 Int_0^1 e^((x+y)^2) dy dx", I8, I8_ref))

    # 9. Integral_0^inf Integral_0^x e^-(x+y) dy dx = P(Y<X), X,Y ~ Exp(1) iid  (exacto 0.5)
    contador = 0
    for _ in range(N):
        x = random.expovariate(1)
        y = random.expovariate(1)
        if y < x:
            contador += 1
    I9 = contador / N
    I9_exacto = 0.5
    resultados.append(("9. Int_0^inf Int_0^x e^-(x+y) dy dx", I9, I9_exacto))

    print(f"Simulaciones por integral: N = {N}\n")
    print(f"{'Integral':<40}{'Monte Carlo':<15}{'Referencia/Exacto':<20}")
    print("-" * 75)
    for nombre, mc, ref in resultados:
        print(f"{nombre:<40}{mc:<15.5f}{ref:<20.5f}")


if __name__ == "__main__":
    main()
