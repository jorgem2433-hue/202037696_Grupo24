# Tarea 3 - Mapeo e integración de variables físicas
# Escenario 4: Analizador de redes eléctricas trifásicas
# Sensor de referencia: Eastron SDM630
# Autor: Jorge Armando Marín - Grupo 202037696_24

# Mapa de registros: la clave es la dirección hexadecimal del sensor
power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0,
    },
}

MAX_INTENTOS = 3


def consultar_registros(registros, max_intentos):
    """Consulta direcciones del mapa con un número limitado de intentos."""
    print("CONSULTA DE REGISTROS - EASTRON SDM630")
    print("Direcciones disponibles:", ", ".join(registros))

    intentos_restantes = max_intentos
    while intentos_restantes > 0:
        direccion = input(
            "\nIngrese la dirección hexadecimal a consultar (ej: 0x00): "
        ).strip()
        registro = registros.get(direccion)

        if registro is not None:
            print(f"\nRegistro encontrado en {direccion}:")
            print(f"  Fase: {registro['phase']}")
            print(f"  Formato de dato: {registro['data_format']}")
            print(f"  Umbral de alarma: {registro['alarm_threshold']}")
            return registro

        intentos_restantes -= 1
        print(
            "Dirección no encontrada. "
            f"Intentos restantes: {intentos_restantes}"
        )

    print("\nSe alcanzó el límite de intentos. "
          "Consulta finalizada por seguridad.")
    return None


if __name__ == "__main__":
    consultar_registros(power_sdm, MAX_INTENTOS)
