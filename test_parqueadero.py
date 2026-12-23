import pytest

from parqueadero import TarifadorParqueadero


@pytest.fixture
def tarifador():
    return TarifadorParqueadero(2.50)


@pytest.mark.parametrize("tarifa", [0, -0.01])
def test_tarifa_invalida(tarifa):
    with pytest.raises(ValueError):
        TarifadorParqueadero(tarifa)


def test_minutos_negativos(tarifador):
    with pytest.raises(ValueError):
        tarifador.calcular_monto(-1)


@pytest.mark.parametrize(
    "minutos, esperado",
    [(0, 0.0), (15, 0.0), (16, 2.50), (60, 2.50),
     (61, 5.00), (120, 5.00), (121, 7.50)],
)
def test_hora_o_fraccion(tarifador, minutos, esperado):
    monto = tarifador.calcular_monto(minutos)
    assert monto == esperado


@pytest.mark.parametrize("minutos, esperado", [(15, 0.0), (16, 2.0), (61, 4.0)])
def test_descuento_estudiante(tarifador, minutos, esperado):
    monto = tarifador.calcular_monto(minutos, es_estudiante=True)
    assert monto == esperado


def test_redondeo_sobre_el_total():
    tarifador = TarifadorParqueadero(2.33)

    monto = tarifador.calcular_monto(61, es_estudiante=True)

    assert monto == 3.73
