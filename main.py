from modelos import usuario
import operaciones as op
import reportes_divisas as rep
import archivos_txt as db

# diccionario principal donde viven todos los usuarios registrados
usuarios_db = {}

# valida el nombre de usuario y lo guarda tanto en el diccionario como en el archivo txt
def registrar_usuario(id_usuario, pin):
    id_usuario = id_usuario.strip()  

    # aqui se ve si el nombre es valido usando condicionales
    if " " in id_usuario or not id_usuario or not id_usuario[0].isalpha() or not (4 <= len(id_usuario) <= 12):
        print("\n[!] el usuario debe empezar con letra, sin espacios y tener entre 4 a 12 caracteres.")
        return False

    if id_usuario.lower() in usuarios_db:
        print("\n[!] ese usuario ya existe, intenta con otro nombree")
        return False

    nuevo_usuario = usuario(id_usuario, pin)
    usuarios_db[id_usuario.lower()] = nuevo_usuario
    db.guardar_datos_txt(usuarios_db)
    print(f"\n[v] usuario '{id_usuario}' registrado con exito")
    return True


# controla el acceso con maximo 3 intentos
def iniciar_sesion():
    print("\n--- INICIO DE SESION ---")
    id_ingresado = input("ingrese su nombre de usuario: ").strip().lower()

    if id_ingresado not in usuarios_db:
        print("[!] el usuario no existe en la base de datos")
        return None

    usr = usuarios_db[id_ingresado]
    intentos = 0

    # este es el bucle para los 3 intentos de contraseña
    while intentos < 3:
        pin_ingresado = input("ingresa su contraseña: ")
        if usr.pin_secreto == pin_ingresado:
            print(f"\n[v] acceso concedido eress bienvenido de vuelta {usr.id_usuario}!")
            return usr
        
        intentos += 1
        print(f"[!] contraseña incorrecta, intentos restantes: {3 - intentos}")

    print("\n[x] haz agotado tus 3 intentos.")
    return None


# este ed el bucle principal del menu que llama a las funciones de los otros archivos
def menu_principal():
    # al arrancar, lee los archivos txt linea por linea para recuperar datos anteriores
    db.cargar_datos_txt(usuarios_db)
    if "primero" not in usuarios_db:
        registrar_usuario("primero", "1234") 

    usuario_actual = None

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
                registrar_usuario(u, p)
            elif opcion == "2":
                usuario_actual = iniciar_sesion()
            elif opcion == "3":
                rep.convertir_a_soles()
            elif opcion == "4":
                db.guardar_datos_txt(usuarios_db)
                print("\ngracias por usar el sistema financiero")
                break
            else:
                print("opcion no valida, pon un numero del 1 al 4.")

        else:
            op.ejecutar_descuento_mensual(usuario_actual)
            db.guardar_datos_txt(usuarios_db)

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
            print("10. Ver historial desde archivo txt")
            print("11. Cerrar sesion")

            opc = input("\nseleccione una opcion: ").strip()
            if opc == "1":
                op.registrar_ingreso(usuario_actual)
                db.guardar_datos_txt(usuarios_db)
            elif opc == "2":
                print(f"\n[v] Saldo general disponible: ${usuario_actual.saldo_general:.2f}")
            elif opc == "3":
                op.asignar_presupuesto_gasto(usuario_actual)
                db.guardar_datos_txt(usuarios_db)
            elif opc == "4":
                op.registrar_gasto(usuario_actual)
                db.guardar_datos_txt(usuarios_db)
            elif opc == "5":
                rep.ver_desglose_gastos(usuario_actual)
            elif opc == "6":
                op.configurar_ahorro_programado(usuario_actual)
                db.guardar_datos_txt(usuarios_db)
            elif opc == "7":
                rep.ver_saldo_total_en_soles(usuario_actual)
            elif opc == "8":
                rep.imprimir_reporte_consolidado(usuario_actual)
            elif opc == "9":
                rep.evaluar_alerta_gastos(usuario_actual)
            elif opc == "10":
                rep.ver_historial_desde_txt(usuario_actual)
            elif opc == "11":
                db.guardar_datos_txt(usuarios_db)
                print(f"\ncerrando sesion de {usuario_actual.id_usuario} :) Adioss...")
                usuario_actual = None 
            else:
                print("opcion fuera de rango. intenta de nuevo.")

if __name__ == "__main__":
    menu_principal()