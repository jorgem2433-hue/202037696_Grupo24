# Tarea 2 - Simulación de lógica de control
# Escenario 2: Dosificación de presión en una red de gas natural
# Sensor de referencia: Telemecanique XMLP010BC71F (0 a 10 bar)
# Autor: Jorge Armando Marín - Grupo 202037696_24

# Umbrales de operación en bar (ajustables por el operario de planta)
UMBRAL_CRITICO = 6.0
UMBRAL_INYECCION = 2.0
UMBRAL_NOMINAL_MAX = 4.5
LECTURAS_MAXIMAS = 10

presion = 1.5  # Lectura inicial del sensor (bar)

for lectura in range(LECTURAS_MAXIMAS):
    if presion >= UMBRAL_CRITICO:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break
    elif presion < UMBRAL_INYECCION:
        print("Acción: Inyectando presión a la red")
        presion += 0.5
    elif presion <= UMBRAL_NOMINAL_MAX:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1
    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8
