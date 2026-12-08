import sqlite3

class GestorBD():
    def __init__(self, archivo="microrred.db"):
        self.archivo = archivo
        self.inicializar_tabla()

    def inicializar_tabla(self):
        with sqlite3.connect(self.archivo) as file:
            cursor = file.cursor()
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS sectores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            demanda_kwh REAL NOT NULL,
            prioridad TEXT NOT NULL
            )
            """)
            file.commit()

    def create(self, nombre: str, demanda_kwh: float, prioridad:str):
        if nombre == "" or demanda_kwh <= 0 or prioridad not in ("Alta", "Media", "Baja"):
            print("[ERROR] Datos inválidos para registrar el sector.")
            return
        with sqlite3.connect(self.archivo) as file:
            cursor = file.cursor()
            cursor.execute("INSERT INTO sectores (nombre, demanda_kwh, prioridad) VALUES (?, ?, ?)",
            (nombre, demanda_kwh, prioridad))
            file.commit()
            print(f"[CREATE] el sector {nombre}, guardado")

    def read(self, prioridad = None):
        with sqlite3.connect(self.archivo) as file:
            cursor = file.cursor()
            if prioridad is not None and prioridad !="":
                cursor.execute("SELECT * FROM sectores WHERE prioridad = ?", (prioridad,))
            else:
                cursor.execute("SELECT * FROM sectores")
            filas = cursor.fetchall()
            sectores_list = []
            for fila in filas:
                sectores_list.append({
                    "id": fila[0],
                    "nombre": fila[1],
                    "demanda_kwh": fila[2],
                    "prioridad": fila[3]
                    }
                )
            return sectores_list

    def update(self, id_sector, demanda_kwh = None, prioridad = None):
        with sqlite3.connect(self.archivo) as file:
            cursor = file.cursor()
            if demanda_kwh is not None and demanda_kwh != "":
                valor_d = float(demanda_kwh)
                cursor.execute("UPDATE sectores SET demanda_kwh = ? WHERE id = ?", (valor_d, id_sector))
                if cursor.rowcount > 0:
                    print(f"[UPDATE] el sector: {id_sector}, se actualizo la demanda a: {demanda_kwh}")
            if prioridad is not None and prioridad != "":
                cursor.execute("UPDATE sectores SET prioridad = ? WHERE id = ?", (prioridad, id_sector))
                if cursor.rowcount > 0:
                    print(f"[UPDATE] el sector: {id_sector}, se actualizo la prioridad a: {prioridad}")
            if not cursor.rowcount > 0:
                print(f"sector {id_sector} no encontrado")
            file.commit()

    def delete(self, id_sector):
        with sqlite3.connect(self.archivo) as file:
            cursor = file.cursor()
            cursor.execute("DELETE FROM sectores WHERE id = ?", (id_sector,))
            file.commit()
            if cursor.rowcount > 0:
                print(f"[DELETE] El sector: {id_sector} se elimino correctamente")
            else:
                print(f"Sector {id_sector} no encontrado")

    def obtener_demanda_total(self):
        with sqlite3.connect(self.archivo) as file:
            cursor = file.cursor()
            cursor.execute("SELECT SUM(demanda_kwh) FROM sectores")
            resultado = cursor.fetchone()
            return float(resultado[0])
        