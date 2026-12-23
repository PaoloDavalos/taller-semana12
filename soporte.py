class ColaSoporte:
    def __init__(self):
        self._tickets = []

    def agregar_ticket(self, codigo: str, prioridad: str) -> None:
        if prioridad not in ("alta", "normal"):
            raise ValueError("La prioridad debe ser alta o normal.")
        if not codigo.strip():
            raise ValueError("El código no puede estar vacío.")

        if prioridad == "alta":
            self._tickets.insert(0, codigo)
        else:
            self._tickets.append(codigo)

    def atender_siguiente(self) -> str:
        if not self._tickets:
            raise IndexError("No hay tickets pendientes.")
        return self._tickets.pop(0)

    def pendientes(self) -> int:
        return len(self._tickets)
