
# ESCENARIO 3: Sistema de Bombeo Hidroeléctrico
# Sensor de nivel ultrasónico Microsonic

nivel = 10
monitoreo = True
lecturas = 0
max_lecturas = 5

print("SISTEMA DE BOMBEO HIDROELÉCTRICO")
print("Sensor ultrasónico Microsonic")

while monitoreo and lecturas < max_lecturas:
    print("\nLectura:", lecturas + 1)
    print("Nivel del tanque:", nivel, "%")

    if nivel == 0 or nivel == 100:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False

    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5

    elif 15 <= nivel <= 85:
        print("Control: Operación hidráulica normal")
        nivel += 2

    else:
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= 4

    lecturas += 1

print("Monitoreo finalizado")
