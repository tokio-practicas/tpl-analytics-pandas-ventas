# Práctica: Análisis de ventas con pandas 🐼

Trabajas como analista de datos en una tienda online. El equipo de
operaciones te ha pasado el histórico de pedidos de 2025
([data/ventas.csv](data/ventas.csv)) y necesita respuestas: cuánto se ha
facturado, qué categorías y productos tiran del negocio, cómo se comporta
cada ciudad y cómo ha evolucionado el año.

Como suele pasar en la vida real, **los datos vienen sucios**: hay filas
duplicadas, valores que faltan y cantidades negativas por errores del
sistema de pedidos. Antes de analizar, toca limpiar.

## 🎯 Objetivos

- Cargar datos con **pandas** y tipar correctamente las fechas.
- Detectar y corregir problemas de calidad de datos.
- Responder preguntas de negocio con agrupaciones y agregaciones.

## 📁 Estructura del proyecto

```
data/ventas.csv          # Dataset de pedidos de 2025 (¡viene sucio!)
src/analisis.py          # ⬅️ AQUÍ trabajas tú: 7 funciones por completar
tests/test_analisis.py   # Tests automáticos (no los modifiques)
requirements.txt         # Dependencias
```

## ✅ Tu tarea

Completa las 7 funciones de [src/analisis.py](src/analisis.py). Cada una
tiene un docstring con instrucciones y pistas:

| # | Función | Qué hace |
|---|---------|----------|
| 1 | `cargar_datos` | Lee el CSV con las fechas como datetime |
| 2 | `limpiar_datos` | Elimina duplicados, nulos y cantidades ≤ 0 |
| 3 | `ingresos_totales` | Facturación total (precio × cantidad) |
| 4 | `ventas_por_categoria` | Ingresos por categoría, de mayor a menor |
| 5 | `top_productos` | Top N productos por unidades vendidas |
| 6 | `ticket_medio_por_ciudad` | Importe medio por pedido en cada ciudad |
| 7 | `evolucion_mensual` | Ingresos por mes (YYYY-MM) |

## 🚀 Cómo trabajar

1. Instala las dependencias (se recomienda un entorno virtual):

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # En Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Implementa las funciones una a una y comprueba tu avance con los tests:

   ```bash
   python -m pytest tests/ -v
   ```

3. Haz commit y push a `main` cuando quieras entregar:

   ```bash
   git add .
   git commit -m "Completa la práctica de análisis de ventas"
   git push
   ```

   Cada push ejecuta la **corrección automática**. Puedes ver el resultado
   en la pestaña *Actions* de tu repositorio y el detalle de tu nota en la
   *Release* que se publica con cada entrega. Puedes entregar tantas veces
   como quieras antes de la fecha límite.

## 🧮 Evaluación

- La práctica se corrige con los tests de `tests/test_analisis.py`
  (12 tests). La **nota es proporcional** al número de tests que pasan.
- No modifiques los tests ni el dataset: la corrección los ignoraría y
  solo te confundirías al comparar resultados en local.
- El feedback del profesor te llegará como comentarios en el
  *Feedback PR* de tu repositorio.

## 💡 Pistas rápidas de pandas

- `pd.read_csv(ruta, parse_dates=[...])`
- `df.drop_duplicates()`, `df.dropna()`, filtrado booleano `df[df["col"] > 0]`
- `df.groupby("col")["otra"].sum()`, `.mean()`, `.sort_values(ascending=False)`
- `df["fecha"].dt.strftime("%Y-%m")`

¡Suerte! 🍀
