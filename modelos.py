import datetime

# tupla con las categorias fijas para que no se modifiquen por error
categorias_validas = ("Comida", "Salud", "Pasaje", "Deudas", "Otros")

# clase para guardar los datos de cada ingreso o gasto como si fuera un recibo
class movimiento:
    def __init__(self, tipo, monto, categoria, descripcion, fecha=None):
        self.tipo = tipo 
        self.monto = float(monto)
        self.categoria = categoria
        self.descripcion = descripcion
        # si no viene una fecha guardada del archivo txt, pone la fecha y hora actual
        self.fecha = fecha if fecha else datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    # aqui se define como se ve el recibo al imprimirlo
    def __str__(self):
        return f"[{self.fecha}] {self.tipo.upper()} - {self.monto:.2f} - Categoria: {self.categoria} ({self.descripcion})"


# clase para manejar las metas de ahorro y calcular cuanto falta
class meta_ahorro:
    def __init__(self, nombre, objetivo):
        self.nombre = nombre
        self.objetivo = float(objetivo)

    # esta funcion devuelve una tupla con 3 datos: (si ya cumplio, cuanto falta, porcentaje)
    def calcular_progreso(self, saldo_disponible):
        falta = self.objetivo - saldo_disponible
        if falta <= 0:
            return (True, 0.0, 100.0)
        porcentaje = (saldo_disponible / self.objetivo) * 100
        return (False, falta, porcentaje)


# clase principal del usuario donde se guarda su saldo, diccionarios y listas
class usuario:
    def __init__(self, id_usuario, pin_secreto):
        self.id_usuario = id_usuario
        self.pin_secreto = pin_secreto
        self.saldo_general = 0.0
        
        # este es el diccionario de gastos armado con un bucle for sobre la tupla
        # la lista guarda dinero asignado y dinero gastado 
        self.gastos = {cat: [0.0, 0.0] for cat in categorias_validas}
        
        # listas para acumular el historial y las metas
        self.movimientos = []
        self.metas = []
        
        # diccionario que configura el ahorro automatico
        self.ahorro_programado = {
            "activo": False,
            "monto": 0.0,
            "meta_destino": ""
        }

    def calcular_saldo_total(self):
        return self.saldo_general