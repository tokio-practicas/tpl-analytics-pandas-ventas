"""Tests automáticos de la práctica de análisis de ventas.

Puedes ejecutarlos en local con:

    python -m pytest tests/ -v

Cada test comprueba una parte de la práctica. La nota del autograding
es proporcional al número de tests que pasan.
"""

import pandas as pd
import pytest
from pandas.api.types import is_datetime64_any_dtype

import analisis

RUTA_CSV = "data/ventas.csv"

COLUMNAS = [
    "id_pedido",
    "fecha",
    "producto",
    "categoria",
    "ciudad",
    "precio_unitario",
    "cantidad",
]

FILAS_BRUTAS = 815
FILAS_LIMPIAS = 766


@pytest.fixture(scope="module")
def bruto():
    return analisis.cargar_datos(RUTA_CSV)


@pytest.fixture(scope="module")
def limpio():
    # DataFrame limpio de referencia, independiente de limpiar_datos()
    # del alumno, para que un fallo en la limpieza no arrastre al resto.
    df = pd.read_csv(RUTA_CSV, parse_dates=["fecha"])
    df = df.drop_duplicates().dropna()
    df = df[df["cantidad"] > 0]
    return df.reset_index(drop=True)


# ---------------------------------------------------------------- cargar_datos

def test_cargar_devuelve_dataframe_completo(bruto):
    assert isinstance(bruto, pd.DataFrame), (
        "cargar_datos debe devolver un DataFrame de pandas"
    )
    assert list(bruto.columns) == COLUMNAS, (
        f"Las columnas deben ser {COLUMNAS}"
    )
    assert len(bruto) == FILAS_BRUTAS, (
        f"El CSV original tiene {FILAS_BRUTAS} filas; no debe limpiarse aquí"
    )


def test_cargar_convierte_fecha_a_datetime(bruto):
    assert is_datetime64_any_dtype(bruto["fecha"]), (
        "La columna 'fecha' debe ser datetime (usa parse_dates en read_csv)"
    )


# --------------------------------------------------------------- limpiar_datos

def test_limpiar_elimina_duplicados(bruto):
    df = analisis.limpiar_datos(bruto)
    assert df.duplicated().sum() == 0, (
        "Quedan filas duplicadas tras limpiar_datos"
    )


def test_limpiar_elimina_nulos(bruto):
    df = analisis.limpiar_datos(bruto)
    assert df.isna().sum().sum() == 0, (
        "Quedan valores nulos tras limpiar_datos"
    )


def test_limpiar_elimina_cantidades_no_positivas(bruto):
    df = analisis.limpiar_datos(bruto)
    assert (df["cantidad"] > 0).all(), (
        "Quedan filas con cantidad <= 0 tras limpiar_datos"
    )


def test_limpiar_numero_de_filas(bruto):
    df = analisis.limpiar_datos(bruto)
    assert len(df) == FILAS_LIMPIAS, (
        f"El DataFrame limpio debe tener {FILAS_LIMPIAS} filas "
        f"(se obtuvieron {len(df)}). Revisa el orden: duplicados, "
        "nulos y cantidades <= 0"
    )


# ------------------------------------------------------------ ingresos_totales

def test_ingresos_totales(limpio):
    resultado = analisis.ingresos_totales(limpio)
    assert resultado == pytest.approx(121593.70, abs=0.01), (
        "Los ingresos totales no coinciden. Recuerda: precio_unitario * cantidad"
    )


# ------------------------------------------------------- ventas_por_categoria

def test_ventas_por_categoria(limpio):
    resultado = analisis.ventas_por_categoria(limpio)
    assert isinstance(resultado, pd.Series), "Debe devolver una Series"
    assert list(resultado.index) == [
        "Electrónica", "Deportes", "Hogar", "Papelería",
    ], "La Series debe estar ordenada de mayor a menor ingreso"
    assert resultado.iloc[0] == pytest.approx(48826.78, abs=0.01), (
        "El ingreso de la primera categoría no coincide"
    )


# --------------------------------------------------------------- top_productos

def test_top_productos_por_defecto(limpio):
    resultado = analisis.top_productos(limpio)
    assert isinstance(resultado, pd.Series), "Debe devolver una Series"
    assert len(resultado) == 5, "Por defecto debe devolver 5 productos"
    assert resultado.index[0] == "Esterilla de yoga", (
        "El producto más vendido por unidades no coincide"
    )
    assert list(resultado.values) == [252, 223, 208, 207, 198], (
        "Las unidades del top 5 no coinciden (ordena de mayor a menor)"
    )


def test_top_productos_con_n_personalizado(limpio):
    resultado = analisis.top_productos(limpio, n=3)
    assert len(resultado) == 3, "Con n=3 debe devolver exactamente 3 productos"


# ------------------------------------------------------ ticket_medio_por_ciudad

def test_ticket_medio_por_ciudad(limpio):
    resultado = analisis.ticket_medio_por_ciudad(limpio)
    assert isinstance(resultado, pd.Series), "Debe devolver una Series"
    assert set(resultado.index) == {
        "Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao",
    }, "Debe haber una entrada por cada ciudad"
    assert resultado.index[0] == "Sevilla", (
        "La Series debe estar ordenada de mayor a menor ticket medio"
    )
    assert resultado["Madrid"] == pytest.approx(143.28, abs=0.01), (
        "El ticket medio de Madrid no coincide (media del importe por pedido)"
    )


# ------------------------------------------------------------ evolucion_mensual

def test_evolucion_mensual(limpio):
    resultado = analisis.evolucion_mensual(limpio)
    assert isinstance(resultado, pd.Series), "Debe devolver una Series"
    assert len(resultado) == 12, "Debe haber 12 meses (año 2025 completo)"
    assert list(resultado.index) == sorted(resultado.index), (
        "Los meses deben estar en orden cronológico"
    )
    assert resultado.index[0] == "2025-01", (
        "El índice debe usar strings con formato YYYY-MM"
    )
    assert resultado["2025-06"] == pytest.approx(11198.67, abs=0.01), (
        "Los ingresos de 2025-06 no coinciden"
    )
