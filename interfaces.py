from abc import ABC, abstractmethod

class IMonitoreable(ABC):
    @abstractmethod
    def mostrar_telemetria(self):
        pass
    @abstractmethod
    def to_dict(self):
        pass