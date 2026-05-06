import logging
from abc import ABC, abstractmethod
from datetime import datetime

# 1. REGISTRO DE ERRORES (LOGS)
# Aqui guardamos los errores para que el programa no se cierre.
logging.basicConfig(
    filename='software_fj_debug.log', 
    level=logging.INFO,
    format='%(asctime)s - %(message)s' 
)

# 2. AVISOS DE ERROR PERSONALIZADOS
# Creamos alertas para el Software
class SoftwareFJError(Exception):
    # alerta de Error general
    pass

class ServicioNoDisponibleError(SoftwareFJError):
    # Alerta si algo ya está reservado o no existe
    pass

class DatosInvalidosError(SoftwareFJError):
    # Alerta si los datos están mal escritos
    pass

# 3. EL MOLDE PRINCIPAL (CLASE ABSTRACTA)
# Es la base para todo lo demás en el sistema.
class EntidadSistema(ABC):
    def __init__(self, id_entidad):
        self._id_entidad = id_entidad
        self._fecha_creacion = datetime.now()

    @abstractmethod
    def mostrar_detalle(self):
        # Todos los hijos deben tener esta función obligatoriamente
        pass

# 4. CLASE PARA CLIENTES
class Cliente(EntidadSistema):
    def __init__(self, id_cliente, nombre, email):
        super().__init__(id_cliente)
        # Usamos __ para que los datos sean privados (protegidos)
        self.__nombre = nombre  
        self.__email = email    

    def mostrar_detalle(self):
        return f"Cliente: {self.__nombre} | ID: {self._id_entidad}"

# 5. PATRON PARA LOS SERVICIOS
class Servicio(EntidadSistema, ABC):
    def __init__(self, id_servicio, nombre_servicio, costo_base):
        super().__init__(id_servicio)
        self.nombre_servicio = nombre_servicio
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self, **kwargs):
        # Aquí se hara el calculo matematico para cada cuenta
        pass

# Adicion al codigo : TIPOS DE SERVICIO 
# Servicio 1: Hospedaje
class ServicioHospedaje(Servicio):
    def calcular_costo(self, noches=1):
        # Multiplicamos el costo por noche
        return self.costo_base * noches

    def mostrar_detalle(self):
        return f"Servicio: Hospedaje en {self.nombre_servicio}"

# Servicio 2: Transporte
class ServicioTransporte(Servicio):
    def calcular_costo(self, pasajeros=1):
        # El costo base es por persona
        return self.costo_base * pasajeros

    def mostrar_detalle(self):
        return f"Servicio: Transporte tipo {self.nombre_servicio}"

# Servicio 3: Guía Turístico
class ServicioGuia(Servicio):
    def calcular_costo(self, horas=1):
        # Cobro por horas de recorrido
        return self.costo_base * horas

    def mostrar_detalle(self):
        return f"Servicio: Guía para {self.nombre_servicio}"

# 6. GESTOR DE RESERVAS
class Reserva:
    def __init__(self, id_reserva, cliente, servicio):
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.servicio = servicio

    def procesar_reserva(self):
        # Usamos try/except para que si algo falla, el programa siga corriendo sin problema
        try:
            logging.info(f"Procesando reserva: {self.id_reserva}")
            print(f"Reserva para: {self.cliente.mostrar_detalle()}")
            # Mostramos que servicio eligió
            print(f"Detalle: {self.servicio.mostrar_detalle()}")

        except Exception as e:
            # Si hay error, lo anota en el archivo y avisa
            logging.error(f"Hubo un fallo: {e}")
            print("Lo sentimos, hubo un error pero el sistema sigue funcionando.")

        finally:
            # Esto se muestrara siempre al finalizar el proceso
            print("Fin del proceso de reserva.")
