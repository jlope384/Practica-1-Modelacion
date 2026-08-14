"""
Ejercicio 4 - Generacion eficiente de 25 Bernoulli(p=0.8) independientes

Procedimiento eficiente: en vez de generar un numero aleatorio U ~ Unif(0,1)
completo (con varias cifras decimales) por cada variable Bernoulli y comparar
U <= 0.8, basta con UN SOLO DIGITO aleatorio (0-9) por variable, ya que
p = 0.8 se representa exactamente con un decimal:

    digito en {0,1,2,3,4,5,6,7}  (8 de 10 valores) -> exito (X = 1), prob 0.8
    digito en {8,9}                                 -> fracaso (X = 0), prob 0.2

Esto permite extraer varios digitos de un mismo numero aleatorio de la tabla
(p.ej. un numero de 5 cifras aporta 5 digitos = 5 variables Bernoulli), en
lugar de "gastar" un numero aleatorio completo por cada variable.
"""

import random

random.seed(2026)

N = 25
UMBRAL_DIGITO = 7  # digitos 0..7 (8 valores) => exito, digitos 8,9 => fracaso


def main():
    digitos = [random.randint(0, 9) for _ in range(N)]
    bernoulli = [1 if d <= UMBRAL_DIGITO else 0 for d in digitos]

    print("Digitos aleatorios generados (uno por variable):")
    print(digitos)
    print("\nSecuencia de 25 Bernoulli(p=0.8):")
    print(bernoulli)
    print(f"\nExitos (1): {sum(bernoulli)} / {N}   -> proporcion = {sum(bernoulli)/N:.2f} (esperado 0.80)")

    print(f"\nNumeros aleatorios (digitos) necesarios: {N}")
    print("Con el metodo NO eficiente (un numero aleatorio completo por variable)")
    print(f"se habrian necesitado {N} numeros aleatorios completos; con el metodo")
    print("eficiente, cada numero aleatorio de la tabla puede aportar tantos digitos")
    print("como cifras tenga, reduciendo la cantidad de numeros aleatorios consultados")
    print("en la tabla (p.ej. 5 numeros de 5 cifras cada uno bastan para las 25 variables).")


if __name__ == "__main__":
    main()
