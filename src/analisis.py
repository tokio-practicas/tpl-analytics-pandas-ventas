"""Práctica: Análisis de ventas con pandas.

Completa las 7 funciones siguiendo las instrucciones de cada docstring.
Puedes comprobar tu avance en cualquier momento ejecutando:

    python -m pytest tests/ -v

No cambies los nombres ni las firmas de las funciones: los tests
automáticos dependen de ellas.
"""

import pandas as pd


def cargar_datos(ruta):
    """Carga el CSV de ventas y devuelve un DataFrame.

    Requisitos:
    - La columna ``fecha`` debe quedar convertida a tipo datetime
      (pista: parámetro ``parse_dates`` de ``pd.read_csv``).

    Args:
        ruta: Ruta al fichero CSV (por ejemplo ``"data/ventas.csv"``).

    Returns:
        pd.DataFrame con los datos tal cual vienen en el fichero
        (sin limpiar), con ``fecha`` como datetime.
    """
    # TODO: implementa esta función
    raise NotImplementedError


def limpiar_datos(df):
    """Limpia el DataFrame de ventas.

    El dataset viene con problemas de calidad intencionados. Debes:
    1. Eliminar las filas duplicadas (duplicados exactos, fila completa).
    2. Eliminar las filas que tengan algún valor nulo.
    3. Eliminar las filas con ``cantidad`` menor o igual que 0
       (son errores del sistema de pedidos).

    Args:
        df: DataFrame original (el que devuelve ``cargar_datos``).

    Returns:
        Un DataFrame nuevo, limpio, con el índice reseteado
        (pista: ``reset_index(drop=True)``). No modifiques el original.
    """
    # TODO: implementa esta función
    raise NotImplementedError


def ingresos_totales(df):
    """Calcula los ingresos totales.

    Los ingresos de cada fila son ``precio_unitario * cantidad``.

    Args:
        df: DataFrame limpio.

    Returns:
        float con los ingresos totales, redondeado a 2 decimales.
    """
    # TODO: implementa esta función
    raise NotImplementedError


def ventas_por_categoria(df):
    """Calcula los ingresos por categoría.

    Args:
        df: DataFrame limpio.

    Returns:
        pd.Series con la categoría como índice y los ingresos
        (precio_unitario * cantidad) como valores, ordenada de mayor
        a menor ingreso y redondeada a 2 decimales.
    """
    # TODO: implementa esta función
    raise NotImplementedError


def top_productos(df, n=5):
    """Devuelve los ``n`` productos más vendidos por unidades.

    Args:
        df: DataFrame limpio.
        n: Número de productos a devolver (por defecto 5).

    Returns:
        pd.Series con el producto como índice y el total de unidades
        vendidas (suma de ``cantidad``) como valores, ordenada de mayor
        a menor, con solo los ``n`` primeros.
    """
    # TODO: implementa esta función
    raise NotImplementedError


def ticket_medio_por_ciudad(df):
    """Calcula el ticket medio (importe medio por pedido) de cada ciudad.

    El importe de cada pedido es ``precio_unitario * cantidad``.

    Args:
        df: DataFrame limpio.

    Returns:
        pd.Series con la ciudad como índice y el importe medio por
        pedido como valor, ordenada de mayor a menor y redondeada
        a 2 decimales.
    """
    # TODO: implementa esta función
    raise NotImplementedError


def evolucion_mensual(df):
    """Calcula los ingresos totales de cada mes.

    Args:
        df: DataFrame limpio (con ``fecha`` como datetime).

    Returns:
        pd.Series con el mes en formato ``"YYYY-MM"`` (string) como
        índice y los ingresos del mes como valores, ordenada
        cronológicamente y redondeada a 2 decimales.
        Pista: ``df["fecha"].dt.strftime("%Y-%m")``.
    """
    # TODO: implementa esta función
    raise NotImplementedError
