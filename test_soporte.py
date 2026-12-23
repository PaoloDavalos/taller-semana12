import pytest

from soporte import ColaSoporte


@pytest.fixture
def cola():
    return ColaSoporte()


def test_cola_vacia(cola):
    assert cola.pendientes() == 0
    with pytest.raises(IndexError):
        cola.atender_siguiente()


def test_atender_reduce_pendientes(cola):
    # Arrange
    cola.agregar_ticket("T1", "normal")
    cola.agregar_ticket("T2", "normal")

    # Act
    codigo = cola.atender_siguiente()

    # Assert
    assert codigo == "T1"
    assert cola.pendientes() == 1


def test_orden_de_prioridades(cola):
    cola.agregar_ticket("N1", "normal")
    cola.agregar_ticket("A1", "alta")
    cola.agregar_ticket("N2", "normal")
    cola.agregar_ticket("A2", "alta")
    assert cola.pendientes() == 4

    atendidos = [cola.atender_siguiente() for _ in range(4)]

    assert atendidos == ["A2", "A1", "N1", "N2"]
    assert cola.pendientes() == 0


@pytest.mark.parametrize("codigo", ["", "   ", "\t"])
def test_codigo_invalido(cola, codigo):
    with pytest.raises(ValueError):
        cola.agregar_ticket(codigo, "alta")
    assert cola.pendientes() == 0


@pytest.mark.parametrize("prioridad", ["baja", "Alta", "", "normal "])
def test_prioridad_invalida(cola, prioridad):
    with pytest.raises(ValueError):
        cola.agregar_ticket("T1", prioridad)
    assert cola.pendientes() == 0
