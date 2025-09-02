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
