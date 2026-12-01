from modelos import movimiento, meta_ahorro, categorias_validas

# LA funcion para depositar dinero en la cuenta del usuario
def registrar_ingreso(usr):
    try:
        monto = float(input("ingrese el monto a depositar: "))
        if monto > 0:
            usr.saldo_general += monto
            mov = movimiento("ingreso", monto, "Ingreso", "Deposito recibido")
            usr.movimientos.append(mov)
            print(f"[v] ingreso de {monto:.2f} abonado con exito.")
        else:
            print("[!] el monto debe ser mayor a 0")
    except ValueError:
        print("[!] es un monto invalido")


# funcion para ponerle un limite o presupuesto a cada categoria del diccionario
def asignar_presupuesto_gasto(usr):
    print("\n--- ORGANIZAR CATEGORIAS DE GASTOS ---")
    print("categorias disponibles:")
    
    # con este bucle for recorremos la tupla de categorias
    for i, cat in enumerate(categorias_validas, 1):
        print(f"{i}. {cat}")

    cat_elegida = input("escribe el nombre de la categoria a organizar: ").strip().capitalize()

    if cat_elegida not in usr.gastos:
        print("[!] esa categoria no existe en tus gastos")
        return

    # esto es por si el usuario escribe letras en vez de numeros
    try:
        monto = float(input(f"cuanto dinero le vas a asignar a {cat_elegida}: "))
        if monto < 0:
            print("[!] el monto no puede ser negativo")
            return

        # sumamos el monto en la posicion 0 de la lista (presupuesto asignado)
        usr.gastos[cat_elegida][0] += monto
        print(f"[v] asignados ${monto:.2f} a {cat_elegida}")
    except ValueError:
        print("[!] ingresa un numero valido")


# funcion para descontar un gasto del saldo general y sumarlo a su categoria
def registrar_gasto(usr):
    print("\n--- REGISTRAR UN GASTO ---")
    print(f"Saldo general disponible: {usr.saldo_general:.2f}")

    print("\ncategorias disponibles: Salud, Comida, Pasaje, Deudas, Otros")
    categoria = input("en que gastaste el dinero: ").strip().capitalize()

    # si escribe una categoria que no existe, se va a "Otros"
    if categoria not in categorias_validas:
        categoria = "Otros"

    try:
        monto = float(input("monto gastado: "))
        if monto <= 0:
            print("[!] el monto debe ser positivo")
            return

        if usr.saldo_general < monto:
            print("[!] operacion rechazada por saldo insuficiente")
            return

        descripcion = input("descripcion breve del gasto: ").strip()

        usr.saldo_general -= monto
        # sumamos el gasto en la posicion 1 de la lista dentro del diccionario
        usr.gastos[categoria][1] += monto

        mov = movimiento("gasto", monto, categoria, descripcion)
        usr.movimientos.append(mov)
        print(f"[v] gasto de ${monto:.2f} registrado en {categoria}.")

    except ValueError:
        print("[!] ingresa un valor numerico")


# funcioN para activar o apagar el descuento automatico de ahorro
def configurar_ahorro_programado(usr):
    print("\n--- CONFIGURAR AHORRO PROGRAMADO ---")
    estado_str = "ACTIVADO" if usr.ahorro_programado["activo"] else "DESACTIVADO"
    print(f"estado actual del ahorro automatico: [{estado_str}]")
    print("1. Activar - Configurar Ahorro Programado")
    print("2. Desactivar Ahorro Programado")
    print("3. Volver al menu")
    opc = input("selecciona una opcion: ")

    if opc == "1":
        try:
            monto = float(input("cuanto dinero quieres descontar mensualmente de tu sueldo: "))
            if monto <= 0:
                print("[!] el monto debe ser mayor a 0")
                return

            nombre_meta = input("nombre de la meta de ahorro destino: ").strip()

            usr.ahorro_programado["activo"] = True
            usr.ahorro_programado["monto"] = monto
            usr.ahorro_programado["meta_destino"] = nombre_meta

            # si la meta no existe en la lista la crea multiplicando el ahorro por 12 meses
            if not any(m.nombre.lower() == nombre_meta.lower() for m in usr.metas):
                usr.metas.append(meta_ahorro(nombre_meta, monto * 12))

            print("\n[v] ahorro programado activado")

        except ValueError:
            print("[!] ingresa un numero correcto.")

    elif opc == "2":
        usr.ahorro_programado["activo"] = False
        print("\n[!] ahorro programado esta desactivado")


# funcion que revisa si el ahorro automatico esta prendido y cobra si alcanza el saldo
def ejecutar_descuento_mensual(usr):
    ahorro = usr.ahorro_programado
    if not ahorro["activo"]:
        return

    monto = ahorro["monto"]

    if usr.saldo_general >= monto:
        usr.saldo_general -= monto
        mov = movimiento("gasto", monto, "Ahorro Automatico", f"Debito a Meta {ahorro['meta_destino']}")
        usr.movimientos.append(mov)
        print(f"\n[PROGRAMADO] se ejecuto el descuento automatico de ${monto:.2f} para tu ahorro '{ahorro['meta_destino']}'.")
    else:
        print(f"\n[ALERTA PROGRAMADA] no se pudo descontar el ahorro mensual de ${monto:.2f} por falta de plata.")