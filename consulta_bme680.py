
# Escenario 1: Sensor de Calidad de Aire Industrial BME680
# Protocolo I2C

mapa_bme680 = {
    "0x60": {
        "status": False,
        "calib_val": 14,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

nombres_registros = {
    "configuracion de filtro": "0x60",
    "control de gas": "0x61",
    "datos de humedad": "0x62"
}

max_intentos = 3
intentos = 0
consulta_exitosa = False

print("SISTEMA DE CONSULTA DEL SENSOR BME680")
print("Registros disponibles:")
print("0x60 - Configuración de filtro")
print("0x61 - Control de gas")
print("0x62 - Datos de humedad")

while intentos < max_intentos:
    print("\n----------------------------------------")
    print("Intento", intentos + 1, "de", max_intentos)

    consulta = input(
        "Ingrese una dirección hexadecimal o nombre del registro: "
    ).strip().lower()

    direccion = nombres_registros.get(consulta, consulta)
    registro = mapa_bme680.get(direccion)

    if registro is not None:
        print("\nCONSULTA EXITOSA")
        print("Dirección:", direccion)
        print("Especificaciones del registro:")

        for parametro, valor in registro.items():
            print(parametro, ":", valor)

        consulta_exitosa = True
        break
    else:
        print("\nCONSULTA NO VALIDA")
        print("El registro ingresado no existe.")
        intentos += 1

if consulta_exitosa:
    print("\nConsulta finalizada correctamente.")
else:
    print("\nSe alcanzó el límite de intentos.")
    print("El programa finalizó de forma controlada.")
