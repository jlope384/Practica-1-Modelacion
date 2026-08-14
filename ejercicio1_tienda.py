"""
Practica 2 - Generacion de Variables Aleatorias Discretas
Problema principal: simulacion de venta de botellas de agua

Politica: se abastece con 3 botellas al inicio de cada dia (sin acarreo
de inventario entre dias). La demanda diaria se genera con el metodo de
la transformada inversa a partir de la siguiente distribucion:

Demanda   0     1     2     3     4     5
Prob.     0.05  0.15  0.30  0.30  0.15  0.05
"""

import random

random.seed(42)  # semilla fija para reproducibilidad

DEMANDAS = [0, 1, 2, 3, 4, 5]
PROBABILIDADES = [0.05, 0.15, 0.30, 0.30, 0.15, 0.05]
INVENTARIO_INICIAL = 3
DIAS = 15

# Construir la distribucion acumulada
acumuladas = []
acumulado = 0.0
for p in PROBABILIDADES:
    acumulado += p
    acumuladas.append(acumulado)


def generar_demanda(u):
    """Transformada inversa: devuelve la demanda asociada al numero
    aleatorio u usando la tabla de probabilidades acumuladas."""
    for demanda, cum in zip(DEMANDAS, acumuladas):
        if u <= cum:
            return demanda
    return DEMANDAS[-1]


def main():
    total_demanda = 0
    total_ventas = 0
    total_faltante = 0
    total_sobrante = 0
    dias_con_faltante = 0
    dias_con_sobrante = 0
    dias_demanda_exacta = 0

    print("=" * 70)
    print("SIMULACION: TIENDA DE CONVENIENCIA - VENTA DE BOTELLAS DE AGUA")
    print(f"Inventario fijo diario: {INVENTARIO_INICIAL} botellas | Periodo: {DIAS} dias")
    print("=" * 70)
    print(f"{'Dia':<5}{'U':<10}{'Demanda':<10}{'Ventas':<10}{'Faltante':<12}{'Sobrante':<10}")
    print("-" * 70)

    for dia in range(1, DIAS + 1):
        u = random.random()
        demanda = generar_demanda(u)
        ventas = min(demanda, INVENTARIO_INICIAL)
        faltante = max(demanda - INVENTARIO_INICIAL, 0)
        sobrante = max(INVENTARIO_INICIAL - demanda, 0)

        total_demanda += demanda
        total_ventas += ventas
        total_faltante += faltante
        total_sobrante += sobrante
        if faltante > 0:
            dias_con_faltante += 1
        if sobrante > 0:
            dias_con_sobrante += 1
        if demanda == INVENTARIO_INICIAL:
            dias_demanda_exacta += 1

        print(f"{dia:<5}{u:<10.4f}{demanda:<10}{ventas:<10}{faltante:<12}{sobrante:<10}")

    print("-" * 70)
    print("\n--- RESUMEN DE LA SIMULACION (15 dias) ---")
    print(f"Demanda total del periodo:            {total_demanda} botellas")
    print(f"Demanda promedio diaria:               {total_demanda/DIAS:.2f} botellas/dia")
    print(f"Ventas totales:                        {total_ventas} botellas")
    print(f"Unidades no vendidas por faltante:      {total_faltante} botellas")
    print(f"Unidades sobrantes (exceso inventario): {total_sobrante} botellas")
    print(f"Dias con faltante de inventario:        {dias_con_faltante} de {DIAS} ({dias_con_faltante/DIAS*100:.1f}%)")
    print(f"Dias con exceso de inventario:          {dias_con_sobrante} de {DIAS} ({dias_con_sobrante/DIAS*100:.1f}%)")
    print(f"Dias con demanda exactamente = 3:       {dias_demanda_exacta} de {DIAS}")
    print(f"Nivel de servicio (dias sin faltante):  {(DIAS-dias_con_faltante)/DIAS*100:.1f}%")
    print(f"Tasa de llenado (ventas/demanda):       {total_ventas/total_demanda*100:.1f}%")
    print(f"Promedio de sobrante por dia:           {total_sobrante/DIAS:.2f} botellas")
    print(f"Promedio de faltante por dia:           {total_faltante/DIAS:.2f} botellas")


if __name__ == "__main__":
    main()
