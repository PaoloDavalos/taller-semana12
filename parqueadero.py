from math import ceil


class TarifadorParqueadero:
    def __init__(self, tarifa_hora: float):
        if tarifa_hora <= 0:
            raise ValueError("La tarifa por hora debe ser positiva.")
        self.tarifa_hora = float(tarifa_hora)

    def calcular_monto(self, minutos: int, es_estudiante: bool = False) -> float:
        if minutos < 0:
            raise ValueError("Los minutos no pueden ser negativos.")
        if minutos <= 15:
            return 0.0

        horas = ceil(minutos / 60)
        monto = horas * self.tarifa_hora
        if es_estudiante:
            return round(monto * 0.80, 2)
        return monto
