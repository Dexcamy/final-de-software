import os
from modelos import usuario, movimiento, meta_ahorro, categorias_validas

archivo_usuarios = "usuarios_data.txt"
archivo_movimientos = "movimientos_data.txt"

# eata funcion es para guardar toda la info de los usuarios en archivos de texto externos
def guardar_datos_txt(usuarios_db):
    # abrimos el archivo en modo escritura  para actualizar los datos
    with open(archivo_usuarios, "w", encoding="utf-8") as f_usr:
        # recorremos el diccionario de usuarios uno por uno ...
        for usr in usuarios_db.values():
            # convertimos el diccionario de gastos a texto separado por comas para guardarlo en una linea
            gastos_txt = ",".join([f"{cat}:{vals[0]}-{vals[1]}" for cat, vals in usr.gastos.items()])
            # hacemos lo mismo con la lista de metas
            metas_txt = ",".join([f"{m.nombre}:{m.objetivo}" for m in usr.metas])
            ahorro_txt = f"{usr.ahorro_programado['activo']}:{usr.ahorro_programado['monto']}:{usr.ahorro_programado['meta_destino']}"
            
            # unimos todo usando el simbolo | ese como separador y saltamos de linea 
            linea = f"{usr.id_usuario}|{usr.pin_secreto}|{usr.saldo_general}|{gastos_txt}|{metas_txt}|{ahorro_txt}\n"
            f_usr.write(linea)

    # guardamos todos los movimientos en otro bloc de notas
    with open(archivo_movimientos, "w", encoding="utf-8") as f_mov:
        for usr in usuarios_db.values():
            for mov in usr.movimientos:
                linea = f"{usr.id_usuario}|{mov.fecha}|{mov.tipo}|{mov.monto}|{mov.categoria}|{mov.descripcion}\n"
                f_mov.write(linea)


# funcion esleer los txt linea por linea y reconstruye los objetos del programa
def cargar_datos_txt(usuarios_db):
    # primero revisamos si el archivo existe para que no salga error la primera vez
    if os.path.exists(archivo_usuarios):
        with open(archivo_usuarios, "r", encoding="utf-8") as f_usr:
            # bucle for que lee el archivo linea por linea
            for linea in f_usr:
                linea = linea.strip()
                if not linea:
                    continue
                
                # cortamos la linea donde vea el simbolo | para recuperar cada dato
                partes = linea.split("|")
                id_usr, pin, saldo, gastos_txt, metas_txt, ahorro_txt = partes
                
                usr = usuario(id_usr, pin)
                usr.saldo_general = float(saldo)
                
                # reconstruimos el diccionario de gastos leyendo cada categoria guardada
                if gastos_txt:
                    for item in gastos_txt.split(","):
                        cat, montos = item.split(":")
                        asig, gast = montos.split("-")
                        if cat in categorias_validas:
                            usr.gastos[cat] = [float(asig), float(gast)]
                
                # reconstruimos la lista de metas
                if metas_txt:
                    for m_item in metas_txt.split(","):
                        nombre_m, obj_m = m_item.split(":")
                        usr.metas.append(meta_ahorro(nombre_m, float(obj_m)))
                
                # reconstruimos el diccionario de ahorro programado
                activo_s, monto_s, destino_s = ahorro_txt.split(":")
                usr.ahorro_programado = {
                    "activo": (activo_s == "True"),
                    "monto": float(monto_s),
                    "meta_destino": destino_s
                }
                
                usuarios_db[id_usr.lower()] = usr

    # ahora lemoss linea por linea el archivo de movimientos para devolverle su historial al usuario
    if os.path.exists(archivo_movimientos):
        with open(archivo_movimientos, "r", encoding="utf-8") as f_mov:
            for linea in f_mov:
                linea = linea.strip()
                if not linea:
                    continue
                
                id_usr, fecha, tipo, monto, cat, desc = linea.split("|")
                clave = id_usr.lower()
                if clave in usuarios_db:
                    mov = movimiento(tipo, float(monto), cat, desc, fecha)
                    usuarios_db[clave].movimientos.append(mov)