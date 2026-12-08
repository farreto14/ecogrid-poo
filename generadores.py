from abc import ABC, abstractmethod
import re
from interfaces import IMonitoreable

class GeneradorEnergia(IMonitoreable, ABC):
    def __init__(self, codigo:str, capacidad_max_kwh:float, salud:float, encendido=True):
        self.__codigo = ""
        self.__capacidad_max_kwh = 0
        self.__salud = 0
        self.__encendido = True
        self.set_codigo(codigo)
        self.set_capacidad_max_kwh(capacidad_max_kwh)
        self.set_salud(salud)
        
    def set_codigo (self, codigo):
        try:
            if re.match(r"^[A-Z]{3}-\d{2}$", codigo):
                self.__codigo = codigo
            else:
                print(f"[ERROR] {codigo} No cumple con la expresion regular")
        except TypeError:
            print(f"[ERROR] {codigo} no cumple con los requisitos del codigo")

    def set_capacidad_max_kwh(self, capacidad_max_kwh:float):
        try:
            if capacidad_max_kwh > 0:
                self.__capacidad_max_kwh = capacidad_max_kwh
            else:
                print(f"[ERROR] La capacidad maxima debe ser mayor a 0")
        except ValueError:
            print(f"[ERROR] Tipo de dato invalido")
        except TypeError:
            print(f"[ERROR] Tipo de dato invalido")

    def set_salud(self, salud):
        try:
            if salud >= 0 and salud <= 100:
                self.__salud = salud
            elif salud < 0:
                self.__salud = 0
            elif salud > 100:
                self.__salud = 100
        except ValueError:
            print(f"[ERROR] {salud} tipo de dato invalido")

    def get_codigo(self): return self.__codigo
    def get_capacidad_max_kwh(self): return self.__capacidad_max_kwh
    def get_salud(self): return self.__salud
    def get_encendido(self):return self.__encendido

    def to_dict(self):
        return {
            "codigo":self.__codigo,
            "capacidad_max_kwh":self.__capacidad_max_kwh,
            "salud": self.__salud,
            "encendido":self.__encendido
        }

    def mostrar_telemetria(self):
        print(f"Codigo: {self.__codigo}")
        print(f"Capacidad maxima en Kwh: {self.__capacidad_max_kwh}")
        print(f"Salud: {self.__salud}")
        print(f"Encendido: {self.__encendido}")

    def realizar_mantenimiento(self, puntos_recuperacion=None):
        if puntos_recuperacion == None:
            self.set_salud(self.__salud + 25)
        else:
            try:
                self.set_salud(self.__salud + puntos_recuperacion)
            except ValueError:
                print(f"[ERROR] {puntos_recuperacion} tipo de dato invalido")
        if self.__salud > 15:
            self.__encendido= True

    def seguridad(self):
        if not self.__encendido or self.__salud <= 15:
            self.__encendido = False
            print(f"[ALERTA] {self.get_codigo()}: apagado por seguridad (salud {self.get_salud():.1f}%) -> 0 kWh")
            return 0
        return 1

    @abstractmethod
    def generar_energia(self, clima):
        pass
    @abstractmethod
    def calcular_costo_mantenimiento(self):
        pass


class PanelSolar(GeneradorEnergia):
    def __init__(self, codigo:str, capacidad_max_kwh:float, salud:float, angulo_inclinacion:float, encendido=True):
        super().__init__(codigo, capacidad_max_kwh, salud, encendido)
        self.__angulo_inclinacion = 0
        self.set_angulo_inclinacion(angulo_inclinacion)

    def set_angulo_inclinacion(self, angulo_inclinacion):
        if angulo_inclinacion >= 0 and angulo_inclinacion <= 90:
            self.__angulo_inclinacion = angulo_inclinacion
        else:
            raise ValueError(f"[ERROR] {angulo_inclinacion} fuera del rango [0-90]")

    def to_dict(self):
        dict = super().to_dict()
        dict["angulo_inclinacion"] = self.__angulo_inclinacion
        dict["clave"] = 1
        return dict

    def mostrar_telemetria(self):
        super().mostrar_telemetria()
        print(f"Angulo de inclinacion: {self.__angulo_inclinacion}")

    def generar_energia(self, clima, desgaste = True):
        if clima == 1: #clima soleado
            factor_clima = 1
        elif clima == 2 or clima == 4: #clima nublado/ventoso
            factor_clima = 0.5
        elif clima == 3: #clima lluvioso
            factor_clima= 0.2
        energia_generada = self.get_capacidad_max_kwh() * factor_clima * (self.get_salud()/100) * self.seguridad()
        if self.get_encendido() and desgaste:
            self.set_salud(self.get_salud() - 5)
            print(f"{self.get_codigo()}: {energia_generada:.2f} kWh | Salud: {self.get_salud():.1f}%")
        return energia_generada

    def calcular_costo_mantenimiento(self):
        desgaste = 100-self.get_salud()
        costo = 15+(desgaste * 0.5)
        return costo
    

class Aerogenerador(GeneradorEnergia):
    def __init__(self, codigo: str,  capacidad_max_kwh:float, salud:float, lontitud_aspas:float, encendido=True):
        super().__init__(codigo, capacidad_max_kwh, salud, encendido)
        self.__longitud_aspas = 0
        self.set_longitud_aspas(lontitud_aspas)

    def set_longitud_aspas(self, longitud_aspas):
        if longitud_aspas > 0:
            self.__longitud_aspas = longitud_aspas
        else:
            raise ValueError(f"[ERROR] La longitud debe ser mayor a 0")

    def to_dict(self):
        dict = super().to_dict()
        dict["longitud_aspas"] = self.__longitud_aspas
        dict["clave"] = 2
        return dict

    def mostrar_telemetria(self):
            super().mostrar_telemetria()
            print(f"Longitud de aspas: {self.__longitud_aspas}")

    def generar_energia(self, clima, desgaste = True):
        if clima == 1 or clima == 2: #clima soleado/nublado
            factor_clima = 0.3
        elif clima == 4: #ventoso
            factor_clima = 1
        elif clima == 3: #clima lluvioso
            factor_clima= 0.7
        energia_generada = self.get_capacidad_max_kwh() * factor_clima * (self.get_salud()/100) * self.seguridad()
        if self.get_encendido() and desgaste:
            self.set_salud(self.get_salud() - 8)
            print(f"{self.get_codigo()}: {energia_generada:.2f} kWh | Salud: {self.get_salud():.1f}%")
        return energia_generada

    def calcular_costo_mantenimiento(self):
        desgaste = 100-self.get_salud()
        costo = 40+(desgaste * 1.2)
        return costo


class MicroTurbinaHidro(GeneradorEnergia):
    def __init__(self, codigo:str, capacidad_max_kwh:float, salud:float, caudal_nominal:float, encendido=True):
        super().__init__(codigo, capacidad_max_kwh, salud, encendido)
        self.__caudal_nominal = 0
        self.set_caudal_nominal(caudal_nominal)

    def set_caudal_nominal(self, caudal_nominal):
        if caudal_nominal > 0:
            self.__caudal_nominal = caudal_nominal
        else:
            raise ValueError(f"[ERROR] El caudal nominal debe ser mayor a 0")

    def to_dict(self):
            dict = super().to_dict()
            dict["caudal_nominal"] = self.__caudal_nominal
            dict["clave"] = 3
            return dict

    def mostrar_telemetria(self):
        super().mostrar_telemetria()
        print(f"Caudal_nominal: {self.__caudal_nominal}")

    def generar_energia(self, clima, desgate = True):
        if clima == 3: #lluvioso
            factor_clima = 1
        elif clima == 1 or clima == 2 or clima == 4: #soleado/nublado/ventoso
            factor_clima = 0.65
        energia_generada = self.get_capacidad_max_kwh() * factor_clima * (self.get_salud()/100) * self.seguridad()
        if self.get_encendido() and desgate:
            self.set_salud(self.get_salud() - 6)
            print(f"{self.get_codigo()}: {energia_generada:.2f} kWh | Salud: {self.get_salud():.1f}%")
        return energia_generada

    def calcular_costo_mantenimiento(self):
        desgaste = 100-self.get_salud()
        costo = 30+(desgaste * 0.8)
        return costo
