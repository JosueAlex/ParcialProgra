# aparato.py

class Aparato:
    # Constructor para inicializar los datos de cada aparato
    def __init__(self, nombre, potencia_watts, horas_diarias, costo_kwh):
        self.nombre = nombre                # Nombre del aparato
        self.potencia_watts = potencia_watts # Potencia en watts
        self.horas_diarias = horas_diarias  # Horas de uso diario
        self.costo_kwh = costo_kwh          # Costo del kWh en dólares

    def consumo_mensual_kwh(self):
        """
        Calcula el consumo mensual en kWh.
        Fórmula: (Potencia (W) * Horas diarias * 30 días) / 1000
        Dividimos entre 1000 para convertir de watts a kilowatts.
        """
        return (self.potencia_watts * self.horas_diarias * 30) / 1000

    def costo_mensual(self):
        """
        Calcula el costo mensual según el consumo y el precio por kWh.
        """
        return self.consumo_mensual_kwh() * self.costo_kwh

    def mostrar_info(self):
        """
        Retorna una cadena con la información detallada del aparato.
        """
        return (f"{self.nombre} | Potencia: {self.potencia_watts}W | "
                f"Horas/día: {self.horas_diarias} | "
                f"Consumo mensual: {self.consumo_mensual_kwh():.2f} kWh | "
                f"Costo mensual: ${self.costo_mensual():.2f}")
# operaciones.py

from aparato import Aparato  # Importamos la clase Aparato

# Lista global donde almacenaremos todos los aparatos registrados
lista_aparatos = []

def registrar_aparato(costo_kwh):
    """
    Registra un nuevo aparato eléctrico pidiendo datos al usuario.
    """
    # Solicitamos los datos del aparato al usuario
    nombre = input("\nIngrese el nombre del aparato: ")
    potencia = float(input("Ingrese la potencia del aparato en watts: "))
    horas = float(input("Ingrese las horas de uso diarias: "))

    # Creamos una instancia de la clase Aparato
    aparato = Aparato(nombre, potencia, horas, costo_kwh)

    # Guardamos el aparato en la lista global
    lista_aparatos.append(aparato)
    print(f"\n✅ {nombre} registrado correctamente.\n")

def mostrar_reporte():
    """
    Muestra un reporte con todos los aparatos, ordenados por mayor consumo mensual.
    También calcula el consumo total y el gasto mensual total.
    """
    # Si no hay aparatos registrados, mostramos un mensaje y salimos
    if not lista_aparatos:
        print("\n⚠ No hay aparatos registrados.\n")
        return

    # Ordenamos la lista de aparatos por mayor consumo mensual
    aparatos_ordenados = sorted(lista_aparatos, key=lambda x: x.consumo_mensual_kwh(), reverse=True)

    # Encabezado del reporte
    print("\n===== REPORTE DE CONSUMO ELÉCTRICO =====")
    print(f"{'Aparato':<20} {'Consumo (kWh)':<15} {'Costo Mensual ($)':<20}")
    print("-" * 55)

    # Variables para acumular consumo y gasto total
    consumo_total = 0
    costo_total = 0

    # Recorremos la lista de aparatos para mostrar la información detallada
    for aparato in aparatos_ordenados:
        consumo = aparato.consumo_mensual_kwh()  # Consumo en kWh
        costo = aparato.costo_mensual()          # Costo mensual en dólares

        consumo_total += consumo  # Sumamos al consumo total
        costo_total += costo      # Sumamos al gasto total

        # Mostramos la información formateada
        print(f"{aparato.nombre:<20} {consumo:<15.2f} ${costo:<20.2f}")

    # Línea divisoria del reporte
    print("-" * 55)
    # Mostramos totales finales
    print(f"Consumo total: {consumo_total:.2f} kWh")
    print(f"Gasto mensual total: ${costo_total:.2f}\n")
