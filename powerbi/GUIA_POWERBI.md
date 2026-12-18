# Guía para armar el tablero de Power BI

**Archivo final:** `powerbi/gas_argentina.pbix` · **Requisito:** Power BI Desktop (solo funciona en Windows).

El tablero se arma a mano en Power BI Desktop siguiendo esta guía. Todo lo que hace falta ya está en esta carpeta:

| Archivo | Para qué |
|---|---|
| `gas_argentina_modelo.xlsx` | Datos: 9 tablas (lo genera `notebooks/04_powerbi.ipynb`) |
| `medidas.dax` | Todas las medidas, listas para copiar y pegar |
| `tema_gas_argentina.json` | Colores y tipografía (misma paleta que los gráficos de Python) |

---

## Paso 1 · Cargar los datos

1. **Inicio → Obtener datos → Libro de Excel** → elegir `gas_argentina_modelo.xlsx`.
2. Marcar las 9 hojas → **Transformar datos**.
3. En Power Query, revisar que las columnas `fecha` sean de tipo **Fecha** y las de `mmm3` de tipo **Número decimal**.
4. En `f_comercio`, filtrar el último mes (está incompleto): `fecha` → Filtros de fecha → *Antes de* → 01/12/2026.
5. **Cerrar y aplicar**.

## Paso 2 · Modelo (vista de modelo)

1. Crear la tabla de años: **Modelado → Nueva tabla** →
   ```
   d_anio = DISTINCT ( d_calendario[anio] )
   ```
2. Marcar `d_calendario` como **tabla de fechas** (columna `fecha`).
3. Crear las relaciones (todas *uno a varios*, dirección de filtro *única*):

| Desde (lado 1) | Hacia (lado varios) |
|---|---|
| `d_anio[anio]` | `d_calendario[anio]` |
| `d_anio[anio]` | `f_produccion_empresa[anio]` |
| `d_anio[anio]` | `f_backtest[anio]` |
| `d_calendario[fecha]` | `f_balance[fecha]` |
| `d_calendario[fecha]` | `f_consumo_sector[fecha]` |
| `d_calendario[fecha]` | `f_produccion_tipo[fecha]` |
| `d_calendario[fecha]` | `f_produccion_cuenca[fecha]` |
| `d_calendario[fecha]` | `f_comercio[fecha]` |
| `d_calendario[fecha]` | `f_pronostico[fecha]` |

4. Ordenar `d_calendario[mes_nombre]` por `d_calendario[mes]` (Herramientas de columnas → Ordenar por columna).
5. Ocultar en la vista de informe las columnas de las tablas de hechos que ya están en las dimensiones (`fecha`, `anio`).

> Es un **modelo estrella**: las dimensiones (calendario, años) filtran a las tablas de hechos. Es la estructura que se espera ver en una entrevista de analista de datos.

## Paso 3 · Medidas

1. **Inicio → Escribir datos → Aceptar** (tabla vacía) y renombrarla `Medidas`.
2. Copiar cada medida de `medidas.dax` con **Nueva medida**.
3. Formatos: `Cobertura %`, `% No convencional`, `% del total (empresa)`, `% del consumo (sector)` y `Error promedio (modelo)` → **Porcentaje**. El resto → número entero con separador de miles.
4. Borrar la columna vacía de la tabla `Medidas` para que quede como tabla de medidas.

## Paso 4 · Tema

**Vista → Temas → Examinar temas** → `tema_gas_argentina.json`.

## Paso 5 · Páginas

Lienzo de 1280 × 720. Cada página lleva arriba un **título que enuncia la conclusión** (como en los gráficos de Python) y abajo la fuente. Botones de navegación entre páginas.

### 1. Carátula
- Título: *Vaca Muerta: ¿Argentina se autoabastece de gas?*
- Subtítulo: *Producción, consumo y comercio exterior de gas natural, 1996–2026*
- Autor, fecha, fuentes, navegador de páginas.

### 2. Resumen
- 4 tarjetas: `Cobertura %` (filtro: 2025) · `% No convencional` (2025) · `Exportaciones` (últimos 12 meses) · `Importaciones GNL` (últimos 12 meses).
- Gráfico de líneas: eje X `d_calendario[anio]`, valor `Cobertura %`, con una línea constante en 100 %.
- Título: *Argentina produce más gas del que consume en el año, pero en invierno lo sigue importando*.

### 3. Producción contra consumo
- Gráfico de líneas: eje X `anio`, valores `Producción` y `Consumo`.
- Gráfico de columnas: eje X `anio`, valor `Saldo estimado` (formato condicional: negativo en rojo).
- Barras horizontales: `f_consumo_sector[sector]` por `Consumo sector`, con un segmentador de años para comparar 2001 y 2014.
- Título: *La producción tocó su máximo en 2004 y el consumo siguió creciendo*.

### 4. Vaca Muerta
- Gráfico de áreas apiladas: eje X `anio` (desde 2009), leyenda `f_produccion_tipo[tipo]`, valor `Producción por tipo`.
- Tarjeta: `% No convencional`.
- Barras horizontales: `f_produccion_empresa[empresa]` (top 6, filtro *N superior*) por `Producción empresa`, con segmentador `d_anio[anio]`.
- Título: *El no convencional pasó del 2 % al 64 % de la producción*.

### 5. Invierno
- Gráfico de líneas: eje X `d_calendario[mes_nombre]`, valores `Producción`, `Consumo` y `Consumo hogares`; segmentador `anio` (selección única, por defecto 2025).
- Tarjeta: `Invierno / verano (hogares)`.
- Título: *En invierno los hogares usan 6 veces más gas que en verano*.

### 6. Comercio exterior
- Gráfico de columnas: eje X `fecha` (mes), valores `Exportaciones` e `Importaciones (negativo)`.
- Gráfico de anillo o barras: `f_comercio[punto]` por `Importaciones`.
- Título: *Argentina exporta todo el año e importa GNL en invierno*.

### 7. Pronóstico
- Gráfico de líneas: eje X `fecha` (2021–2026), valores `Consumo real (hogares)`, `Pronóstico (hogares)`, `Pronóstico bajo` y `Pronóstico alto` (las dos últimas en línea punteada clara).
- Tabla: `f_backtest[modelo]` con `Error promedio (modelo)`, ordenada de menor a mayor.
- Tarjeta: `Pronóstico invierno 2026`.
- Título: *Para pronosticar el invierno, el promedio de los últimos 3 años le ganó a los modelos complejos*.

### 8. Notas sobre los datos
- Fuentes, unidades (MMm³), período de cada tabla y limitaciones (copiar de `docs/INFORME.md`, sección 5).

## Paso 6 · Revisión final

- [ ] Todas las cifras coinciden con las del informe (cobertura 2025: 121 %; no convencional 2025: 64 %; invierno/verano: ~6x).
- [ ] Cada título enuncia una conclusión.
- [ ] Cada gráfico tiene unidades y fuente.
- [ ] Ningún gráfico usa dos ejes Y.
- [ ] Guardar como `powerbi/gas_argentina.pbix` y exportar a PDF (`Archivo → Exportar → PDF`) como `powerbi/gas_argentina.pdf`.
- [ ] Capturas de cada página en `powerbi/capturas/` para el README.
