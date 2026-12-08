import json
from generadores import GeneradorEnergia, PanelSolar, MicroTurbinaHidro, Aerogenerador

class gestor:
    def __init__(self, archivo="generadores.json"):
        self.__archivo = archivo
        self.__list = []

    def agregar_generador(self, generador):
        if generador.get_codigo() != "" and generador.get_capacidad_max_kwh() != 0:
            for i in self.__list:
                if i.get_codigo() == generador.get_codigo():
                    print(f"[ERROR] Este generador ya existe")
                    return
            self.__list.append(generador)
            print(f"[OK] datos guardados en memoria")
        else:
            print(f"No se pudo guardar el generador por datos invalidos")

    def escribir_json(self):
        lista_dict=[]
        for i in self.__list:
            lista_dict.append(i.to_dict())
        try:
            with open (self.__archivo, 'w', encoding='utf-8') as file:
                json.dump(lista_dict, file, indent=4)
                print(f"datos respaldados en {self.__archivo}")
        except IOError:
            print(f"[ERROR] Ocurrió un problema al intentar escribir el archivo JSON.")

    def leer_json(self):
        try:
            with open (self.__archivo, 'r', encoding='utf-8') as file:
                datos = json.load(file)
                self.__list = []
                for i in datos:
                    codigo= i["codigo"]
                    capacidad_max_kwh = i["capacidad_max_kwh"]
                    salud = i["salud"]
                    encendido = i["encendido"]
                    if i["clave"] == 1:
                        nuevo_generador = PanelSolar(codigo, capacidad_max_kwh, salud, i["angulo_inclinacion"], encendido) 
                    elif i["clave"] == 2:
                        nuevo_generador = Aerogenerador(codigo, capacidad_max_kwh, salud, i["longitud_aspas"], encendido)
                    elif i["clave"] == 3:
                        nuevo_generador = MicroTurbinaHidro(codigo, capacidad_max_kwh, salud, i["caudal_nominal"], encendido)
                    self.__list.append(nuevo_generador)
                print("Se cargaron los datos correctamente")
        except FileNotFoundError:
            print(f"[ERROR]El archivo aun no existe")
        except json.JSONDecodeError:
            print(f"[ERROR] El archivo JSON tiene un formato dañado o está vacío")

    def get_list(self): 
        return self.__list

    def filtrar_generador(self, codigo):
        for i in self.__list:
            if i.get_codigo() == codigo:
                print(f"[generador encontrado]")
                return i
        print(f"generador no encontrado")
