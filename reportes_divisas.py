import os
from archivos_txt import archivo_movimientos

# diccionario con los tipos de cambio respecto al sol
tasas_divisas = {"USD": 3.75, "EUR": 4.10, "ARS": 0.004}

# muestra cuanto se asigno y cuanto se gasto en cada categoria
def ver_desglose_gastos(usr):
    print("\n--- DESGLOSE DE GASTOS POR CATEGORIA ---")
    gastos_totales = 0.0

    # est6e bucle desempaqueta la lista [asignado, gastado] de cada categoria
    for cat, (asignado, gastado) in usr.gastos.items():
        restante = asignado - gastado
        print(f"- {cat:<10} - Asignado: ${asignado:.2f} - Gastado: ${gastado:.2f} - Restante: ${restante:.2f}")
        gastos_totales += gastado

    print(f"TOTAL GASTADO GENERAL: ${gastos_totales:.2f}")


# esto es la calculadora para pasar moneda extranjera a soles
def convertir_a_soles():
    print("\n--- CONVERSION DE DIVISAS A SOLES ---")
    print("tasas del dia disponibles respecto a 1 Sol:")
    
    for divisa, tasa in tasas_divisas.items():
        print(f"- {divisa}: S/. {tasa}")

    moneda = input("\nque moneda extranjera tienes? (USD , EUR , ARS): ").strip().upper()
    if moneda not in tasas_divisas:
        print("[!] esa moneda no la trabajamos todavia.")
        return

    try:
        monto = float(input(f"ingrese el monto en {moneda}: "))
        tasa = tasas_divisas[moneda]
        soles = monto * tasa
        print(f"\n[v] ${monto:.2f} {moneda} equivalen a: S/. {soles:.2f}")
    except ValueError:
        print("[!] numero invalido.")


# convierte todo el saldo disponible del usuario a soles
def ver_saldo_total_en_soles(usr):
    saldo_dolares = usr.calcular_saldo_total()
    tasa_usd = tasas_divisas["USD"]
    saldo_soles = saldo_dolares * tasa_usd

    print("\n--- PATRIMONIO CONSOLIDADO EN SOLES ---")
    print(f"Saldo Total en USD: ${saldo_dolares:.2f}")
    print(f"Cambio  : S/. {tasa_usd:.2f}")
    print(f"EQUIVALENTE TOTAL: S/. {saldo_soles:.2f}")


# arma el resumen completo de saldo, gastos, metas y ahorro 
def imprimir_reporte_consolidado(usr):
    print(f"\n--- REPORTE FINANCIERO: {usr.id_usuario.upper()} ---")

    print("\n1. SALDO GENERAL DISPONIBLE:")
    print(f" SALDO TOTAL: ${usr.calcular_saldo_total():.2f}")
    print("\n2. GASTOS DESGLOSADOS POR CATEGORIA:")
    
    for cat, (asig, gast) in usr.gastos.items():
        print(f"   - {cat:<12} - Gastado: ${gast:.2f} - Asignado: ${asig:.2f}")

    print("\n3. ESTADO DE METAS DE AHORRO:")
    if not usr.metas:
        print("no tienes metas registradas aun")
    else:
        for m in usr.metas:
            # aqui recibimos los 3 valores de la tupla que devuelve EL  calciular progreso 
            cumplida, falta, pct = m.calcular_progreso(usr.calcular_saldo_total())
            if cumplida:
                print(f"   - Meta: {m.nombre} - ¡CONSEGUIDA! Ya tienes el objetivo completo.")
            else:
                print(f"   - Meta: {m.nombre} - Progreso: {pct:.1f}% - Te faltan: ${falta:.2f}")
                
    print("\n4. SISTEMA DE AHORRO PROGRAMADO:")
    estado = "ACTIVO" if usr.ahorro_programado["activo"] else "DESACTIVADO"
    print(f"   - Estado: [{estado}] - Monto Mensual: ${usr.ahorro_programado['monto']:.2f}")

    tasa_usd = tasas_divisas["USD"]
    soles = usr.calcular_saldo_total() * tasa_usd
    print("\n5. VALOR TOTAL EN SOLES:")
    print(f" S/. {soles:.2f}")


# calcula que porcentaje de los ingresos ya se gasto y lanza alerta si pasa del 80% JSJSA 
def evaluar_alerta_gastos(usr):
    ingresos = sum(m.monto for m in usr.movimientos if m.tipo == "ingreso")
    gastos = sum(m.monto for m in usr.movimientos if m.tipo == "gasto")

    if ingresos == 0:
        print("\n[!] registra un ingreso primero para calcular el porcentaje de gastos.")
        return

    porcentaje = (gastos / ingresos) * 100
    print(f"\nhas gastado el {porcentaje:.1f}% de tus ingresos totales.")

    if porcentaje >= 80:
        print("¡ALERTA ROJAAA! Te gastaste casi todo el dinero. Cierra la billetera por favor!")
    else:
        print("Tus gastos se mantienen en un rango aceptable")


# lee directamente el archivo externo linea por linea para mostrar los recibos
def ver_historial_desde_txt(usr):
    print("\n--- HISTORIAL DE MOVIMIENTOS (DESDE ARCHIVO TXT) ---")
    if not os.path.exists(archivo_movimientos):
        print("[!] aun no hay movimientos guardados en el archivo.")
        return

    encontrados = 0
    with open(archivo_movimientos, "r", encoding="utf-8") as archivo:
        # bucle for que lee linea por linea el bloc de notas
        for linea in archivo:
            datos = linea.strip().split("|")
            # verificamos que la linea pertenezca al usuario que inicio sesion
            if len(datos) == 6 and datos[0].lower() == usr.id_usuario.lower():
                _, fecha, tipo, monto, cat, desc = datos
                print(f"[{fecha}] {tipo.upper()} - ${float(monto):.2f} - {cat} ({desc})")
                encontrados += 1

    if encontrados == 0:
        print("no tienes movimientos registrados todavia.")