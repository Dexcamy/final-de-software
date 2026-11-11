import datetime
import math

# ESTO ES DE LAS ESTRUCTURAS DE DATS
class movimiento:
    def __init__(self, tipo, monto, categoria, descripcion):
        self.tipo = tipo 
        self.monto = monto
        self.categoria = categoria
        self.descripcion = descripcion
        self.fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    # aqui se define como se ve el recibo
    def __str__(self):
        return f"[{self.fecha}] {self.tipo.upper()} - {self.monto:.2f} - Categoria: {self.categoria} ({self.descripcion})"


class meta_ahorro:
    def __init__(self, nombre, objetivo):
        self.nombre = nombre
        self.objetivo = objetivo

    def calcular_progreso(self, saldo_disponible):
        falta = self.objetivo - saldo_disponible
        if falta <= 0:
            return True, 0.0, 100.0
        porcentaje = (saldo_disponible / self.objetivo) * 100
        return False, falta, porcentaje


class usuario:
    def __init__(self, id_usuario, pin_secreto):
        self.id_usuario = id_usuario
        self.pin_secreto = pin_secreto
        self.saldo_general = 0.0
        
        # este es el diccionario de gastos
        self.gastos = {
            "Comida": [0.0, 0.0],
            "Salud": [0.0, 0.0],
            "Pasaje": [0.0, 0.0],
            "Deudas": [0.0, 0.0],
            "Otros": [0.0, 0.0]
        }
        self.movimientos = []
        self.metas = []
        
        # esta parte es la que configura el ahorro
        self.ahorro_programado = {
            "activo": False,
            "monto": 0.0,
            "meta_destino": ""
        }

    def calcular_saldo_total(self):
        return self.saldo_general


# AQUI ESTAN LAS FfUNCIONES DEL PROGRMA 
class sistema_financiero:
    def __init__(self):
        self.usuarios = {}  
        self.tasas_divisas = {"USD": 3.75, "EUR": 4.10, "ARS": 0.004}

    def registrar_usuario(self, id_usuario, pin):
        id_usuario = id_usuario.strip()  

        # aqui se ve si el nombre es valido
        if " " in id_usuario or not id_usuario[0].isalpha() or not (4 <= len(id_usuario) <= 12):
            print("\n[!] error: el usuario debe empezar con letra, sin espacios y tener entre 4 y 12 caracteres.")
            return False

        if id_usuario.lower() in self.usuarios:
            print("\n[!] ese usuario ya existe, intenta con otro nombre")
            return False

        nuevo_usuario = usuario(id_usuario, pin)
        self.usuarios[id_usuario.lower()] = nuevo_usuario
        print(f"\n[v] usuario '{id_usuario}' registrado con exito")
        return True

    def iniciar_sesion(self):
        print("\n--- INICIO DE SESION ---")
        id_ingresado = input("ingrese su nombre de usuario: ").strip().lower()

        if id_ingresado not in self.usuarios:
            print("[!] el usuario no existe en la base de datos")
            return None

        usr = self.usuarios[id_ingresado]
        intentos = 0

        # este es el bucle para los intentos
        while intentos < 3:
            pin_ingresado = input("ingrese su PIN de seguridad: ")
            if usr.pin_secreto == pin_ingresado:
                print(f"\n[v] acceso concedido eress bienvenido de vuelta {usr.id_usuario}!")
                return usr
            
            intentos += 1
            print(f"[!] PIN incorrecto. intentos restantes: {3 - intentos}")

        print("\n[x] haz agotado tus 3 intentos. por tu seguridad te bloqueamos la entrada por ahora.")
        return None

    def asignar_presupuesto_gasto(self, usr):
        print("\n--- ORGANIZAR CATEGORIAS DE GASTOS ---")
        print("categorias disponibles:")
        
        # con este bucle se pueden ver las categorias
        for i, cat in enumerate(usr.gastos.keys(), 1):
            print(f"{i}. {cat}")

        cat_elegida = input("escribe el nombre de la categoria a organizar: ").strip().capitalize()

        if cat_elegida not in usr.gastos:
            print("[!] esa categoria no existe en tus gastos")
            return

        # esto es si el usuario escribe letras en vez de numeros
        try:
            monto = float(input(f"cuanto dinero le vas a asignar a {cat_elegida}?: "))
            if monto < 0:
                print("[!] el monto no puede ser negativo")
                return

            usr.gastos[cat_elegida][0] += monto
            print(f"[v] asignados ${monto:.2f} a {cat_elegida}")
        except ValueError:
            print("[!] ingresa un numero valido")

    def registrar_gasto(self, usr):
        print("\n--- REGISTRAR UN GASTO ---")
        print(f"Saldo general disponible: {usr.saldo_general:.2f}")

        print("\ncategorias disponibles: Salud, Comida, Pasaje, Deudas, Otros")
        categoria = input("en que gastaste el dinero?: ").strip().capitalize()

        if categoria not in usr.gastos:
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
            usr.gastos[categoria][1] += monto

            mov = movimiento("gasto", monto, categoria, descripcion)
            usr.movimientos.append(mov)
            print(f"[v] gasto de ${monto:.2f} registrado en {categoria}.")

        except ValueError:
            print("[!] ingresa un valor numerico")

    def ver_desglose_gastos(self, usr):
        print("\n--- DESGLOSE DE GASTOS POR CATEGORIA ---")
        gastos_totales = 0.0

        # muestra cada categora y sus montos
        for cat, (asignado, gastado) in usr.gastos.items():
            restante = asignado - gastado
            print(f"- {cat:<10} - Asignado: ${asignado:.2f} - Gastado: ${gastado:.2f} - Restante: ${restante:.2f}")
            gastos_totales += gastado

        print(f"TOTAL GASTADO GENERAL: ${gastos_totales:.2f}")

    # ESTA PARTE ED LA DE EL AHORRO 

    def configurar_ahorro_programado(self, usr):
        print("\n--- CONFIGURAR AHORRO PROGRAMADO ---")
        estado_str = "ACTIVADO" if usr.ahorro_programado["activo"] else "DESACTIVADO"
        print(f"estado actual del ahorro automatico: [{estado_str}]")
        print("1. Activar / Configurar Ahorro Programado")
        print("2. Desactivar Ahorro Programado")
        print("3. Volver al menu")
        opc = input("selecciona una opcion: ")

        if opc == "1":
            try:
                monto = float(input("cuanto dinero quieres descontar mensualmente de tu sueldo?: "))
                if monto <= 0:
                    print("[!] el monto debe ser mayor a 0")
                    return

                nombre_meta = input("nombre de la meta de ahorro destino: ").strip()

                usr.ahorro_programado["activo"] = True
                usr.ahorro_programado["monto"] = monto
                usr.ahorro_programado["meta_destino"] = nombre_meta

                if not any(m.nombre.lower() == nombre_meta.lower() for m in usr.metas):
                    usr.metas.append(meta_ahorro(nombre_meta, monto * 12))

                print("\n[v] ahorro programado activado con exito. la disciplina te llevara lejos!")

            except ValueError:
                print("[!] ingresa un numero correcto.")

        elif opc == "2":
            usr.ahorro_programado["activo"] = False
            print("\n[!] ahorro programado desactivado. recuerda no gastarte la plata que era para tu futuro.")

    def ejecutar_descuento_mensual(self, usr):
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

    # ESTO ES PARA CONVERTIR EL DINERO 

    def convertir_a_soles(self):
        print("\n--- CONVERSION DE DIVISAS A SOLES ---")
        print("tasas del dia disponibles respecto a 1 Sol:")
        
        for divisa, tasa in self.tasas_divisas.items():
            print(f"- {divisa}: S/. {tasa}")

        moneda = input("\nque moneda extranjera tienes? (USD , EUR , ARS): ").strip().upper()
        if moneda not in self.tasas_divisas:
            print("[!] esa moneda no la trabajamos todavia.")
            return

        try:
            monto = float(input(f"ingrese el monto en {moneda}: "))
            tasa = self.tasas_divisas[moneda]
            soles = monto * tasa
            print(f"\n[v] ${monto:.2f} {moneda} equivalen a: S/. {soles:.2f} PEN")
        except ValueError:
            print("[!] numero invalido.")

    def ver_saldo_total_en_soles(self, usr):
        saldo_dolares = usr.calcular_saldo_total()
        tasa_usd = self.tasas_divisas["USD"]
        saldo_soles = saldo_dolares * tasa_usd

        print("\n--- PATRIMONIO CONSOLIDADO EN SOLES ---")
        print(f"Saldo Total en USD: ${saldo_dolares:.2f}")
        print(f"Cambio  : S/. {tasa_usd:.2f}")
        print(f"EQUIVALENTE TOTAL: S/. {saldo_soles:.2f}")

    # ESTO ES PARA VER LOS MOVIMIENTOS 

    def imprimir_reporte_consolidado(self, usr):
        print(f"\n--- REPORTE FINANCIERO: {usr.id_usuario.upper()} ---")

        print("\n1. SALDO GENERAL DISPONIBLE:")
        print(f" SALDO TOTAL: ${usr.calcular_saldo_total():.2f}")
        print("\n2. GASTOS DESGLOSADOS POR CATEGORIA:")
        
        # este bucle muestra los movimientos
        for cat, (asig, gast) in usr.gastos.items():
            print(f"   - {cat:<12} - Gastado: ${gast:.2f} - Asignado: ${asig:.2f}")

        # y esto el estado de las metas
        print("\n3. ESTADO DE METAS DE AHORRO:")
        if not usr.metas:
            print("no tienes metas registradas aun")
        else:
            # este bucle es para calcular nuestro progreso
            for m in usr.metas:
                cumplida, falta, pct = m.calcular_progreso(usr.calcular_saldo_total())
                if cumplida:
                    print(f"   - Meta: {m.nombre} - ¡CONSEGUIDA! Ya tienes el objetivo completo.")
                else:
                    print(f"   - Meta: {m.nombre} - Progreso: {pct:.1f}% - Te faltan: ${falta:.2f}")
                    
        print("\n4. SISTEMA DE AHORRO PROGRAMADO:")
        estado = "ACTIVO" if usr.ahorro_programado["activo"] else "DESACTIVADO"
        print(f"   - Estado: [{estado}] - Monto Mensual: ${usr.ahorro_programado['monto']:.2f}")

        tasa_usd = self.tasas_divisas["USD"]
        soles = usr.calcular_saldo_total() * tasa_usd
        print("\n5. VALOR TOTAL EN MONEDA NACIONAL (SOLES):")
        print(f" S/. {soles:.2f}")

    # ESTO ES PARA LAS ALERTAS
    def evaluar_alerta_gastos(self, usr):
        # aqui se suman los ingresos y gastos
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


# ESTO ES DEL MENU INTERACTIVO
def menu_principal():
    sistema = sistema_financiero()
    sistema.registrar_usuario("admin", "1234") 

    usuario_actual = None

    # este es el bucle principall
    while True:
        if not usuario_actual:
            print("\n--- SISTEMA FINANCIERO PERSONAL ---")
            print("1. Registrar nuevo usuario")
            print("2. Iniciar sesión")
            print("3. Convertir a Soles")
            print("4. Salir del programa")

            opcion = input("\nseleccione una opcion: ").strip()
            if opcion == "1":
                u = input("crea tu nombre de usuario: ")
                p = input("crea tu PIN numerico: ")
                sistema.registrar_usuario(u, p)
            elif opcion == "2":
                usuario_actual = sistema.iniciar_sesion()
            elif opcion == "3":
                sistema.convertir_a_soles()
            elif opcion == "4":
                print("\ngracias por usar el sistema financiero")
                break
            else:
                print("opcion no valida, pon un numero del 1 al 4.")

        else:
            sistema.ejecutar_descuento_mensual(usuario_actual)

            print(f"\n--- PANEL DE CONTROL DE USUARIO: {usuario_actual.id_usuario.upper()} ---")
            print("1. Registrar un ingreso de dinero")
            print("2. Ver saldo disponible")
            print("3. Asignar presupuesto a una categoria de gasto")
            print("4. Registrar gasto pagado desde una categoria")
            print("5. Ver desglose de gastos por categoria")
            print("6. Configurar / Alternar Ahorro Programado")
            print("7. Ver total en Soles")
            print("8. IMPRIMIR REPORTE FINANCIERO")
            print("9. Ver alerta de porcentaje de gastos")
            print("10. Cerrar sesion")

            opc = input("\nseleccione una opcion: ").strip()
            if opc == "1":
                try:
                    monto = float(input("ingrese el monto a depositar: "))
                    if monto > 0:
                        usuario_actual.saldo_general += monto
                        mov = movimiento("ingreso", monto, "Ingreso", "Deposito recibido")
                        usuario_actual.movimientos.append(mov)
                        print(f"[v] ingreso de {monto:.2f} abonado con exito.")
                    else:
                        print("[!] el monto debe ser mayor a 0")
                except ValueError:
                    print("[!] es un monto invalido")

            elif opc == "2":
                print(f"\n[v] Saldo general disponible: ${usuario_actual.saldo_general:.2f}")
            elif opc == "3":
                sistema.asignar_presupuesto_gasto(usuario_actual)
            elif opc == "4":
                sistema.registrar_gasto(usuario_actual)
            elif opc == "5":
                sistema.ver_desglose_gastos(usuario_actual)
            elif opc == "6":
                sistema.configurar_ahorro_programado(usuario_actual)
            elif opc == "7":
                sistema.ver_saldo_total_en_soles(usuario_actual)
            elif opc == "8":
                sistema.imprimir_reporte_consolidado(usuario_actual)
            elif opc == "9":
                sistema.evaluar_alerta_gastos(usuario_actual)
            elif opc == "10":
                print(f"\ncerrando sesion de {usuario_actual.id_usuario} :) Adioss...")
                usuario_actual = None 
            else:
                print("opcion fuera de rango. intenta de nuevo.")

if __name__ == "__main__":
    menu_principal()