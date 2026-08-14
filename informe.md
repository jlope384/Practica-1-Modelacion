# Práctica 2 — Generación de Variables Aleatorias Discretas
CC2017 - Modelación y Simulación | Ciclo 2, 2026

---

## Ejercicio 1 — Simulación de la tienda de conveniencia

**Archivo:** `ejercicio1_tienda.py`

### Metodología

Se generó la demanda diaria mediante el **método de la transformada inversa**: para cada día se
genera un número aleatorio `U ~ Unif(0,1)` y se compara contra la tabla de probabilidades
acumuladas de la demanda:

| Demanda | Prob. | Prob. acumulada |
|---|---|---|
| 0 | 0.05 | 0.05 |
| 1 | 0.15 | 0.20 |
| 2 | 0.30 | 0.50 |
| 3 | 0.30 | 0.80 |
| 4 | 0.15 | 0.95 |
| 5 | 0.05 | 1.00 |

Cada día la tienda repone hasta 3 botellas (no se acarrea inventario entre días, según el
enunciado). Con la demanda del día se calculan:

- **Ventas** = mín(demanda, 3)
- **Faltante** (demanda insatisfecha) = máx(demanda − 3, 0)
- **Sobrante** (exceso de inventario) = máx(3 − demanda, 0)

### Resultados (semilla fija = 42, 15 días)

```
Día  U         Demanda   Ventas    Faltante    Sobrante
1    0.6394    3         3         0           0
2    0.0250    0         0         0           3
3    0.2750    2         2         0           1
4    0.2232    2         2         0           1
5    0.7365    3         3         0           0
6    0.6767    3         3         0           0
7    0.8922    4         3         1           0
8    0.0869    1         1         0           2
9    0.4219    2         2         0           1
10   0.0298    0         0         0           3
11   0.2186    2         2         0           1
12   0.5054    3         3         0           0
13   0.0265    0         0         0           3
14   0.1988    1         1         0           2
15   0.6499    3         3         0           0
```

**Resumen (15 días):**

| Métrica | Valor |
|---|---|
| Demanda total | 29 botellas |
| Demanda promedio diaria | 1.93 botellas |
| Ventas totales | 28 botellas |
| Unidades perdidas por faltante | 1 botella |
| Unidades sobrantes | 17 botellas |
| Días con faltante | 1 de 15 (6.7%) |
| Días con exceso de inventario | 9 de 15 (60.0%) |
| Nivel de servicio (días sin faltante) | 93.3% |
| Tasa de llenado (ventas/demanda) | 96.6% |
| Sobrante promedio por día | 1.13 botellas |
| Faltante promedio por día | 0.07 botellas |

### Análisis y conclusión

La demanda esperada teórica es `E[D] = 0(.05)+1(.15)+2(.30)+3(.30)+4(.15)+5(.05) = 2.5`
botellas/día, por debajo del inventario fijo de 3. Esto explica el patrón observado: la política
de abastecerse con 3 botellas diarias **casi nunca genera pérdida de ventas** (solo 6.7% de los
días, y con una tasa de llenado de 96.6%), pero **genera exceso de inventario la mayoría de los
días** (60% de los días con sobrante, en promedio 1.13 botellas sin vender por día).

En términos de negocio, esto sugiere que **abastecerse con 3 botellas es una política demasiado
conservadora**: prioriza casi por completo evitar quedarse sin producto, a costa de mantener
inventario sin vender más de la mitad de los días. Si el costo de una venta perdida es
significativamente mayor que el costo de una botella no vendida (p. ej. se puede vender al día
siguiente o el costo de mantenerla es bajo), 3 botellas puede seguir siendo razonable. Pero si el
espacio de almacenamiento es limitado (como menciona el enunciado) o el sobrante representa un
costo real, sería recomendable **evaluar una política de 2 botellas diarias**, ya que la demanda
más frecuente (moda) es 2 y 3 (ambas con probabilidad 0.30) y la media (2.5) está más cerca de 2
que de 4 o 5. Una reposición de 2 botellas reduciría el sobrante de forma importante, a cambio de
un aumento moderado en los días con faltante — ese trade-off debería cuantificarse con costos
reales de faltante vs. sobrante antes de decidir.

---

## Ejercicio 2 — Algoritmo eficiente para variable aleatoria discreta

**Archivo:** `ejercicio2_algoritmo_eficiente.py`

Se pide un algoritmo eficiente para `X` con `P(X=1)=0.30, P(X=2)=0.20, P(X=3)=0.35, P(X=4)=0.15`.

**Idea:** en el método de la transformada inversa, el número de comparaciones hasta encontrar el
valor de `X` se minimiza en promedio si los valores se evalúan en **orden decreciente de
probabilidad**, ya que los casos más frecuentes se resuelven en la primera o segunda comparación.

Orden usado: 3 (0.35), 1 (0.30), 2 (0.20), 4 (0.15).

**Algoritmo:**
```
Generar U ~ Unif(0,1)
Si U < 0.35              → X = 3
Si 0.35 ≤ U < 0.65        → X = 1
Si 0.65 ≤ U < 0.85        → X = 2
En otro caso              → X = 4
```

Número esperado de comparaciones con este orden: `1(.35)+2(.30)+3(.20)+4(.15) = 2.15`, mejor que
`2.35` que resultaría de usar el orden original (1,2,3,4).

**Verificación empírica (N = 200,000):**

| X | P(X) teórica | P(X) simulada |
|---|---|---|
| 1 | 0.3000 | 0.3008 |
| 2 | 0.2000 | 0.1992 |
| 3 | 0.3500 | 0.3489 |
| 4 | 0.1500 | 0.1511 |

Las frecuencias simuladas coinciden con las teóricas, confirmando la validez del algoritmo.

---

## Ejercicio 3 — Problema de los aciertos (matching problem)

**Archivo:** `ejercicio3_cartas.py`

Se simuló el barajado de 100 cartas 10,000 veces, contando en cada corrida el número de
"aciertos" `N` (cartas que caen en su propia posición).

**Resultados de la simulación:**

| Métrica | Estimado | Exacto |
|---|---|---|
| E[N] | 0.9937 | 1 |
| Var(N) | 0.9876 | 1 |

**Valores exactos:** para el número de puntos fijos de una permutación aleatoria de `n`
elementos, se cumple `E[N] = 1` para cualquier `n`, y `Var(N) = 1` para todo `n ≥ 2` (resultado
exacto, no solo asintótico). Esto se debe a que si `I_i` es el indicador de que la carta `i` cae
en la posición `i`, `E[I_i] = 1/n` y, aunque los `I_i` no son independientes, la covarianza entre
pares se cancela de forma que la varianza total de `N = ΣI_i` se mantiene en 1.

Las estimaciones de la simulación (0.9937 y 0.9876) están muy cerca de los valores exactos (1 y
1), lo que confirma la validez del modelo y de la simulación.

---

## Ejercicio 4 — Generación eficiente de Bernoulli(p=0.8)

**Archivo:** `ejercicio4_bernoulli.py`

**Procedimiento eficiente:** dado que `p = 0.8` se representa exactamente con **un solo dígito
decimal**, no es necesario generar un número aleatorio `U` completo (con varias cifras) para cada
variable Bernoulli. Basta con extraer **un dígito aleatorio (0–9)** por variable:

- dígito ∈ {0,1,2,3,4,5,6,7} (8 de 10 valores) → éxito, `X = 1` (prob. 0.8)
- dígito ∈ {8,9} → fracaso, `X = 0` (prob. 0.2)

Esto permite aprovechar **cada cifra** de un número aleatorio de la tabla como una variable
Bernoulli independiente: un número de, por ejemplo, 5 cifras genera 5 variables Bernoulli en
lugar de solo una.

**Resultado de la simulación (25 variables):**

```
Dígitos: [1, 5, 8, 8, 1, 3, 9, 9, 8, 6, 9, 8, 7, 9, 7, 3, 0, 9, 1, 1, 4, 1, 7, 0, 7]
Bernoulli: [1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1]
Éxitos: 16/25 (proporción 0.64, esperado 0.80 — variación normal por tamaño de muestra pequeño)
```

**¿Cuántos números aleatorios fueron necesarios?** Con el procedimiento eficiente se usaron **25
dígitos aleatorios** (uno por variable), en vez de 25 números aleatorios completos. Si los
números aleatorios de la tabla tienen, por ejemplo, 5 cifras cada uno, solo se necesitarían **5
números aleatorios de la tabla** (5 números × 5 dígitos = 25 dígitos) para generar las 25
variables Bernoulli, en lugar de 25 números aleatorios completos con el método ineficiente.

---

## Ejercicio 5 — Lanzamiento de dados hasta cubrir todas las sumas

**Archivo:** `ejercicio5_dados.py`

Se simuló el lanzamiento repetido de un par de dados hasta que las 11 sumas posibles (2 a 12)
ocurrieran al menos una vez, repitiendo el experimento 20,000 veces.

**Resultado:**

| Métrica | Valor |
|---|---|
| Número esperado de lanzamientos (estimado) | 61.70 |
| Desviación estándar | 36.56 |
| Mínimo observado | 12 |
| Máximo observado | 470 |

No existe una fórmula cerrada simple para este problema (a diferencia del problema clásico del
coleccionista de cupones con resultados equiprobables), ya que las 11 sumas de dos dados **no**
tienen la misma probabilidad (2 y 12 tienen probabilidad 1/36 cada una, mientras que 7 tiene
probabilidad 6/36). Esto explica por qué el número esperado de lanzamientos (≈62) es mucho mayor
que 11: se necesitan en promedio muchos lanzamientos adicionales para que aparezcan las sumas
extremas (2 y 12), que son las más raras.

---

## Ejercicio 6 — Estimación de la suma de valores distintos en una lista grande

Sea una lista de `n` elementos (posiciones `1,...,n`), donde el valor `v(i)` está asociado al
elemento que ocupa la posición `i`, y un mismo elemento puede repetirse en múltiples posiciones de
la lista. Se desea estimar la suma de los valores de los elementos **distintos**, contando cada
uno una sola vez, sin necesidad de recorrer toda la lista.

**Procedimiento:**

1. Elegir una posición `I` uniformemente al azar entre `1,...,n`.
2. Sea `m(I)` el número de veces que el elemento ubicado en la posición `I` aparece repetido en
   toda la lista (su multiplicidad).
3. Definir el estimador `X = v(I) / m(I)`.
4. Repetir `N` veces de forma independiente y promediar: `X̄ = (1/N) Σ X_k`.
5. Estimar la suma como `n · X̄`.

**Por qué funciona:** agrupando la suma por elementos distintos (sean `K` elementos distintos,
con valor `v_k` y multiplicidad `m_k` cada uno, de forma que `Σ m_k = n`):

```
E[X] = (1/n) Σ_{i=1}^{n} v(i)/m(i) = (1/n) Σ_{k=1}^{K} m_k · (v_k / m_k) = (1/n) Σ_{k=1}^{K} v_k
```

Por lo tanto `n · E[X] = Σ_k v_k`, es decir, `n · X̄` es un **estimador insesgado** de la suma de
los valores distintos. La división entre `m(I)` es precisamente lo que corrige el hecho de que
los elementos repetidos tienen más probabilidad de ser muestreados: cada elemento distinto
contribuye su valor completo exactamente una vez "en expectativa", sin importar cuántas veces
aparezca en la lista. En la práctica, `m(I)` puede obtenerse con una estructura auxiliar (p. ej.
una tabla hash que cuenta ocurrencias) sin necesidad de recorrer la lista completa en cada
muestreo.

---

## Ejercicio 7 — Algoritmo de tasas de riesgo (hazard rates) discretas

**(a) Distribución de `Y` en el Paso 2**

`Y = Int(log(U)/log(1−λ)) + 1` es el generador estándar por transformada inversa de una variable
**Geométrica de parámetro λ** (número de ensayos independientes Bernoulli(λ) hasta el primer
éxito), con función de masa `P(Y = k) = (1−λ)^{k−1} λ`, para `k = 1, 2, 3, ...`.

Esto se obtiene invirtiendo la CDF de la geométrica: `P(Y ≤ k) = 1 − (1−λ)^k`. Igualando a `1−U`
(que tiene la misma distribución que `U`) y despejando `k`, se obtiene `k = log(U)/log(1−λ)`, y se
toma la parte entera más 1 para obtener el menor entero que satisface la desigualdad.

**(b) Qué hace el algoritmo**

El algoritmo genera `X` mediante una técnica de **adelgazamiento (thinning)**, análoga a la usada
para simular procesos de Poisson no homogéneos: como las tasas reales `λ_n` son desconocidas o
variables pero están acotadas por una tasa constante `λ` fácil de simular, el algoritmo:

1. Genera "saltos" candidatos usando una geométrica de parámetro `λ` (la tasa máxima), acumulando
   la posición candidata en `S` (Pasos 2–3). Esto equivale a simular, paso a paso, una secuencia
   de ensayos Bernoulli(λ) independientes hasta el primer "éxito candidato".
2. Cuando se llega a un candidato `S`, se decide si se **acepta** como el verdadero evento `X = S`
   con probabilidad `λ_S/λ` (Pasos 4–5), comparando un nuevo uniforme contra ese cociente.
3. Si se rechaza, se continúa generando nuevos saltos geométricos desde `S` (por la propiedad de
   falta de memoria de la geométrica, esto es válido: seguir acumulando desde `S` es equivalente a
   reiniciar el proceso).

En esencia, se sobre-genera candidatos con la tasa máxima `λ` (fácil de simular) y luego se
"adelgaza" (rechaza) cada candidato con la probabilidad adecuada para que la tasa efectiva en cada
punto `n` sea exactamente `λ_n`.

**(c) `X` tiene tasas de riesgo discretas `{λ_n}`**

Hay que mostrar que `P(X = n | X ≥ n) = λ_n` para todo `n`. Por construcción, en cada paso entero
`n` ocurre un "candidato" con probabilidad `λ` (dado por la geométrica, que es equivalente a una
sucesión de Bernoulli(λ) independientes), y, condicional a que ocurre un candidato en `n`, éste se
acepta como el evento real con probabilidad `λ_n/λ`, de forma independiente del pasado (los
uniformes usados en cada ronda son independientes entre sí y de las rondas anteriores). Entonces,
la probabilidad de que el verdadero evento ocurra exactamente en `n`, dado que no ha ocurrido
antes, es:

```
P(candidato en n) · P(aceptar | candidato en n) = λ · (λ_n / λ) = λ_n
```

y esta probabilidad no depende de la historia previa (por la falta de memoria de la geométrica y
la independencia de los uniformes de aceptación/rechazo). Por definición, esto es exactamente lo
que significa que `X` tenga tasa de riesgo discreta `λ_n` en cada `n`. Como `0 ≤ λ_n ≤ λ`, el
cociente `λ_n/λ` siempre está en `[0,1]`, por lo que el algoritmo está bien definido.

---

## Ejercicio 8 — Generación de una distribución condicional

Se desea generar `W` con `P(W = i) = P(X = i | Y = j)` para un `j` fijo con `P(Y = j) > 0`,
usando el algoritmo:

```
(a) Generar un valor de la distribución de X.
(b) Sea i el valor generado en (a).
(c) Generar un número aleatorio U.
(d) Si U < P(Y = j | X = i), hacer W = i y detenerse.
(e) En caso contrario, regresar a (a).
```

**Demostración:** en cada ronda se genera un candidato `I` con la distribución de `X`, y se acepta
con probabilidad `P(Y=j | X=i)`. Sea `A` el evento "el candidato de esta ronda es aceptado". Para
cualquier valor `i` con `P(X=i) > 0`:

```
P(I = i, A) = P(I = i) · P(A | I = i) = P(X = i) · P(Y = j | X = i)
```

Por la definición de probabilidad condicional, `P(X=i) · P(Y=j | X=i) = P(X=i, Y=j)`, así que:

```
P(I = i, A) = P(X = i, Y = j)
```

Sumando sobre todos los valores posibles de `i`:

```
P(A) = Σ_i P(X = i, Y = j) = P(Y = j)
```

Como cada ronda es independiente e idénticamente distribuida, y el algoritmo se detiene en la
primera ronda aceptada, la distribución del valor `I` **condicionado a ser aceptado** es:

```
P(I = i | A) = P(I = i, A) / P(A) = P(X = i, Y = j) / P(Y = j) = P(X = i | Y = j)
```

que es exactamente `P(W = i)`. Como el valor de `W` que produce el algoritmo es el valor de `I`
en la primera ronda aceptada, se concluye que `P(W = i) = P(X = i | Y = j)`, como se quería
demostrar. ∎

---

## Ejercicio 9 — Aproximación de integrales por simulación (Monte Carlo)

**Archivo:** `ejercicio9_integrales.py`

**Métodos usados:**

- **Intervalo finito `[a,b]`:** `X ~ Unif(a,b)`, la integral se estima como
  `(b−a) · promedio(f(X))`.
- **Intervalo infinito `[0,∞)`:** sustitución `y = 1/(1+x)`, de donde `x = (1−y)/y`,
  `dx = dy/y²`, con `y ∈ (0,1)`:
  `∫₀^∞ f(x) dx = ∫₀¹ f((1−y)/y) / y² dy`, que se estima muestreando `y ~ Unif(0,1)`.
- **Intervalo `(−∞,∞)` de función par:** se usa `2 · (integral en [0,∞))`.
- **Integral 9 (`∫₀^∞∫₀^x e^{-(x+y)} dy dx`):** como `e^{-(x+y)} = e^{-x}·e^{-y}` son exactamente
  las densidades de dos exponenciales(1) independientes, la integral equivale a
  `P(Y < X)` con `X, Y ~ Exponencial(1)` i.i.d., y se estima generando pares de exponenciales
  directamente (más eficiente que la sustitución general).

**Resultados (N = 300,000 simulaciones por integral):**

| Integral | Monte Carlo | Exacto / referencia numérica |
|---|---|---|
| 3. `∫₀¹ exp(eˣ) dx` | 6.30354 | 6.31656 |
| 4. `∫₀¹ (1−x²)^(3/2) dx` | 0.59053 | 0.58905 (exacto: `3π/16`) |
| 5. `∫₋₂² e^(x+x²) dx` | 93.61880 | 93.16275 |
| 6. `∫₀^∞ x(1+x²)⁻² dx` | 0.50038 | 0.50000 (exacto: `1/2`) |
| 7. `∫₋∞^∞ e^(−x²) dx` | 1.77451 | 1.77245 (exacto: `√π`) |
| 8. `∫₀¹∫₀¹ e^((x+y)²) dy dx` | 4.88906 | 4.89916 |
| 9. `∫₀^∞∫₀^x e^-(x+y) dy dx` | 0.50123 | 0.50000 (exacto: `1/2`, = `P(Y<X)`) |

Las integrales 3, 5 y 8 no tienen forma cerrada elemental; se usó integración numérica de alta
precisión (regla de Simpson) como referencia. En todos los casos las estimaciones por simulación
se aproximan a los valores de referencia con error relativo menor al 1%, lo que confirma que los
métodos de sustitución para dominios infinitos y el reconocimiento de la integral 9 como una
probabilidad de exponenciales fueron aplicados correctamente.

---

## Conclusión general

La práctica confirma que el método de la transformada inversa (Ejercicios 1, 2) y las técnicas de
aceptación-rechazo/adelgazamiento (Ejercicios 7, 8) son herramientas generales para generar
variables aleatorias discretas a partir de números uniformes, y que la simulación de Monte Carlo
permite tanto evaluar políticas operativas (Ejercicio 1: la política de 3 botellas resulta
conservadora frente a una demanda media de 2.5) como aproximar cantidades analíticamente difíciles
o imposibles de calcular en forma cerrada (Ejercicios 3, 5, 9 e integrales del Ejercicio 9), con
buena precisión cuando el número de repeticiones es suficientemente grande.
