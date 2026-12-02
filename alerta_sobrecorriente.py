# Tarea 4 - Prácticas simuladas (optimización de CPU y PEP 8)
# Escenario 1: Alertas por sobrecorriente en una subestación eléctrica
# Autor: Jorge Armando Marín - Grupo 202037696_24
#
# Resultado medido en Google Colab con %%timeit:
#   Código original (bucle for):   1.23 ms
#   Código optimizado (operador in): 62.9 µs  -> unas 19.5 veces más rápido

# Historial simulado de 30 000 lecturas de corriente (A)
HISTORIAL_CORRIENTES = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
UMBRAL_SOBRECORRIENTE = 25.0


def buscar_valor_critico(valor, historial):
    """Verifica si un valor existe en el historial y si supera el umbral.

    El operador 'in' recorre la lista en código C dentro de CPython y se
    detiene en cuanto encuentra el valor, por eso es mucho más rápido que
    el bucle for original, aunque sigue siendo una búsqueda O(N).
    """
    existe = valor in historial

    if existe and valor > UMBRAL_SOBRECORRIENTE:
        print(
            "ALERTA DE SOBRECORRIENTE DETECTADA EN LA SUBESTACIÓN: "
            "EL VALOR SUPERA LOS LÍMITES"
        )
    return existe


if __name__ == "__main__":
    buscar_valor_critico(30.2, HISTORIAL_CORRIENTES)
