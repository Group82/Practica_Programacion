# 1. Importación de librerias
import logging  # Librería para el registro de eventos y errores en archivos externos.
from abc import ABC, abstractmethod  # Herramientas para definir clases y métodos abstractos.
from datetime import datetime  # Librería para gestionar fechas y marcas de tiempo del sistema.

# 2. Registro de Errores (LOGS)
# Aqui guardamos los errores para que el programa no se cierre.
# Configuramos el archivo fisico para auditar eventos y fallos sin detener la ejecucion.
logging.basicConfig(
    filename='software_fj_debug.log', 
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s' 
)

# 3. Aviso de Errores
# Creamos alertas para el Software que permiten capturar fallos especificos del negocio.
# Estas clases heredan de Exception para tipificar errores de datos o disponibilidad.
class SoftwareFJError(Exception):
    # Clase base para todas las excepciones personalizadas del sistema Software FJ.
    pass

class ServicioNoDisponibleError(SoftwareFJError):
    # Alerta especifica para cuando un recurso (sala, equipo) ya esta ocupado.
    pass

class DatosInvalidosError(SoftwareFJError):
    # Alerta para capturar entradas de usuario que no cumplen con el formato requerido.
    pass

# 4. Plantilla Principal (Clase Abstracta)
# Es la base para todo lo demás en el sistema.
# Define la estructura obligatoria que deben seguir todos los objetos del software.
class EntidadSistema(ABC):
    def __init__(self, id_entidad):
        # Inicializacion de atributos comunes: Identificador unico y marca de tiempo.
        self._id_entidad = id_entidad
        self._fecha_creacion = datetime.now()

    @abstractmethod
    def mostrar_detalle(self):
        # Metodo abstracto: obliga a las clases hijas a implementar su propia visualizacion.
        pass

# 5. Clase para clientes
class Cliente(EntidadSistema):
    def __init__(self, id_cliente, nombre, email):
        # Validación: Garantizamos la integridad de los datos desde el inicio.
        if not nombre or not email:
            raise DatosInvalidosError("El nombre y el email son requisitos obligatorios.")
            
        super().__init__(id_cliente)
        # Encapsulación: Atributos privados (__) para proteger la informacion del cliente.
        self.__nombre = nombre  
        self.__email = email    

    def mostrar_detalle(self):
        return f"Cliente: {self.__nombre} | ID: {self._id_entidad}"

# 6. Plantilla para los servicios
class Servicio(EntidadSistema, ABC):
    def __init__(self, id_servicio, nombre_servicio, costo_base):
        super().__init__(id_servicio)
        self.nombre_servicio = nombre_servicio
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self, **kwargs):
        # Definicion para el calculo de costos (Polimorfismo).
        pass

# Servivios Especializados (Herencia y Polimorfismos) 
class ReservaSalas(Servicio):
    def calcular_costo(self, horas=1, impuesto=0.19):
        # Implementacion de costo basado en tiempo con cargo de impuestos.
        return (self.costo_base * horas) * (1 + impuesto)

    def mostrar_detalle(self):
        return f"Servicio: Reserva de Sala - {self.nombre_servicio}"

class AlquilerEquipos(Servicio):
    def calcular_costo(self, dias=1, descuento=0):
        # Implementacion de costo por dias con aplicacion de descuentos opcionales.
        return (self.costo_base * dias) - descuento

    def mostrar_detalle(self):
        return f"Servicio: Alquiler de Equipo - {self.nombre_servicio}"

class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, sesiones=1):
        # Implementacion de costo por sesion tecnica profesional.
        return self.costo_base * sesiones

    def mostrar_detalle(self):
        return f"Servicio: Asesoría Técnica - {self.nombre_servicio}"

# 7. Gestor de reservas
class Reserva:
    def __init__(self, id_reserva, cliente, servicio, duracion):
        # Validación de Parametros: Manejo de logica inconsistente.
        if duracion <= 0:
            raise DatosInvalidosError("La duracion del servicio debe ser mayor a cero.")
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion

    def procesar_reserva(self):
        # Estructura try/except/finally para asegurar la continuidad del sistema ante fallos.
        try:
            logging.info(f"Procesando transaccion: {self.id_reserva}")
            print(f"Iniciando registro para: {self.cliente.mostrar_detalle()}")
            
            # Simulacion de error de negocio (Servicio no disponible).
            if self.id_reserva == "FALLA_DISP":
                raise ServicioNoDisponibleError("Error de disponibilidad: El recurso ya se encuentra asignado.")

            # Polimorfismo: Se calcula el costo segun el tipo de objeto servicio.
            costo_final = self.servicio.calcular_costo(horas=self.duracion)
            print(f"Reserva Confirmada: {self.servicio.mostrar_detalle()} | Total: ${costo_final}")

        except ServicioNoDisponibleError as e:
            logging.warning(f"Reserva denegada: {e}")
            print(f"AVISO: {e}")
        except Exception as e:
            logging.error(f"Error critico procesado: {e}")
            print("Error interno detectado. El sistema se mantiene estable.")

        finally:
            # Mensaje de cierre de proceso, garantizando el flujo de la aplicacion.
            print("Fin del proceso de reserva.")

# 8. Simulación de Operaciones (10 CASOS)
def ejecutar_simulacion():
    print("Simulaciones - SOFTWARE FJ")
    
    # Manejo de listas internas para gestionar los objetos de servicios disponibles.
    servicios = [
        ReservaSalas("S01", "Sala de Conferencias", 60000),
        AlquilerEquipos("E01", "Estacion de Trabajo", 40000),
        AsesoriaEspecializada("A01", "Consultoría en Datos", 120000)
    ]
    # Banco de pruebas con registros mezclados validos e invalidos.
    casos = [
        ("R01", "Ramon Herrera", "ramon@mail.com", servicios[0], 4), # 1. Éxitoso
        ("R02", "Ana Maria", "ana@mail.com", servicios[1], 2),          # 2. Éxitoso
        ("R03", "", "error@mail.com", servicios[2], 1),                # 3. ERROR: Nombre vacio
        ("R04", "Luis Perez", "luis@mail.com", servicios[0], -3),       # 4. ERROR: Duracion negativa
        ("FALLA_DISP", "Pedro Ruiz", "pedro@mail.com", servicios[2], 1), # 5. ERROR: No disponible
        ("R05", "Marta Gomez", "marta@mail.com", servicios[1], 5),      # 6. Éxitoso
        ("R06", "Jorge Tovar", "jorge@mail.com", servicios[0], 2),      # 7. Éxitoso
        ("R07", "Sofia Rico", "sofia@mail.com", servicios[2], 3),       # 8. Éxitoso
        ("R08", "Raul Lopez", "raul@mail.com", servicios[1], 1),       # 9. Éxitoso
        ("R09", "Elena Paz", "elena@mail.com", servicios[0], 2),        # 10. Éxitoso
    ]

    for id_r, nom, mail, serv, dur in casos:
        print("-" * 40)
        try:
            # Uso de bloques try/except/else para el control de flujo
            p = Cliente(id_r, nom, mail)
            t = Reserva(id_r, p, serv, dur)
            t.procesar_reserva()
        except SoftwareFJError as e:
            # Captura de excepciones personalizadas.
            print(f"EXCEPCIÓN CAPTURADA: {e}")
            logging.error(f"Fallo controlado en simulación: {e}")
        else:
            print("Operación finalizada correctamente en el sistema.")

    print("\n Proceso de Simulación Terminado: Sistema Totalmente Operativo")

if __name__ == "__main__":
    # Ejecucion automatica de la simulacion para presentar resultados.
    ejecutar_simulacion()