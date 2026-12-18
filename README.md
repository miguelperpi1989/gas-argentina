<p align="center"><img src="figuras/portada.jpg" alt="Yacimiento de gas al atardecer" width="100%"><br><sub>Imagen ilustrativa generada con IA.</sub></p>

# Vaca Muerta: ¿Argentina se autoabastece de gas?

*[English version](README.en.md)*

**Argentina produce más gas del que consume en el año, pero en invierno lo sigue importando.**
Análisis de 30 años de producción, consumo y comercio exterior de gas natural (1996–2026), con datos públicos oficiales.

`Python` · `pandas` · `matplotlib` · `statsmodels` · `Jupyter` · `Power BI`

![Argentina exporta todo el año e importa GNL en invierno](figuras/05_comercio_exterior.png)

## Hallazgos principales

1. **Del déficit al superávit.** La producción cubría el 149 % del consumo en 2001, cayó al 97 % en 2013–2015 y volvió al **121 % en 2025**. La caída combinó menos producción (−20 % desde el máximo de 2004) y más consumo (+33 %, impulsado por la generación eléctrica).
2. **Gracias a Vaca Muerta.** El gas no convencional pasó del **2 % al 64 % de la producción** entre 2009 y 2025, mientras el convencional caía un 61 %.
3. **Concentrado.** Casi todo el no convencional sale de la cuenca Neuquina, y tres empresas producen el 58 %.
4. **El invierno sigue siendo el cuello de botella.** Los hogares consumen 6 veces más gas en invierno que en verano. En los últimos 12 meses se exportaron 2.860 millones de m³ y se importaron 1.602, casi todo GNL por barco en invierno.
5. **Para pronosticar el invierno, lo simple gana.** El promedio de los últimos 3 inviernos (4,8 % de error) superó a Holt-Winters y a SARIMA en una validación temporal de 10 años.

**Conclusión:** Argentina ya se autoabastece de gas en el año, pero no en el pico de demanda. El desafío pasó de producir a transportar y almacenar.

<table>
<tr>
<td><img src="figuras/01_cobertura_anual.png" alt="Cobertura anual"></td>
<td><img src="figuras/02_produccion_por_tipo.png" alt="Producción por tipo"></td>
</tr>
<tr>
<td><img src="figuras/04_invierno.png" alt="Consumo en invierno"></td>
<td><img src="figuras/07_comparacion_modelos.png" alt="Comparación de modelos"></td>
</tr>
</table>

## Pregunta de investigación

¿En qué medida el crecimiento de Vaca Muerta permitió que Argentina se autoabastezca de gas, y por qué el país sigue importando en invierno?

El marco teórico, los objetivos y las hipótesis se desarrollan en [docs/FUNDAMENTACION.md](docs/FUNDAMENTACION.md). Los resultados completos están en [docs/INFORME.md](docs/INFORME.md).

## Estructura

```
gas-argentina/
├── datos/
│   ├── crudos/          Datos originales descargados (públicos)
│   ├── procesados/      Tablas limpias generadas por 01_limpieza
│   └── DATOS.md         Diccionario de datos y fuentes
├── notebooks/
│   ├── 01_limpieza.ipynb    Unión de fuentes, unidades y chequeos de consistencia
│   ├── 02_analisis.ipynb    Seis preguntas, seis gráficos
│   ├── 03_pronostico.ipynb  Pronóstico del consumo de invierno con validación temporal
│   └── 04_powerbi.ipynb     Modelo estrella para el tablero de Power BI
├── figuras/             Gráficos generados por los notebooks
├── src/
│   ├── estilo.py        Estilo común de los gráficos
│   └── nombres.py       Limpieza de nombres de empresas
├── powerbi/             Tablero interactivo: modelo de datos, medidas DAX, tema y guía
└── docs/
    ├── FUNDAMENTACION.md    Introducción, marco teórico, objetivos e hipótesis
    ├── INFORME.md           Resultados y discusión
    └── BITACORA.md          Decisiones tomadas y por qué
```

## Datos

Todas las fuentes son públicas y oficiales:

| Fuente | Período |
|---|---|
| Producción y consumo de gas natural (Ministerio de Economía, datos.gob.ar) | 1996–2026 |
| Producción por tipo: convencional, shale y tight (Secretaría de Energía, SESCO) | 2009–2026 |
| Importaciones y exportaciones por punto de frontera (Secretaría de Energía) | 2025–2026 |
| Precios del gas en boca de pozo (Secretaría de Energía) | 2019–2026 |

El detalle de columnas, unidades y chequeos se encuentra en [datos/DATOS.md](datos/DATOS.md).

> El archivo de producción por yacimiento (113 MB) no se incluye en el repositorio por superar el límite de GitHub. Se descarga desde [datos.energia.gob.ar](https://datos.energia.gob.ar/dataset/produccion-de-petroleo-y-gas-tablas-dinamicas).

## Cómo reproducirlo

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
cd notebooks
../.venv/bin/jupyter nbconvert --to notebook --execute --inplace 01_limpieza.ipynb 02_analisis.ipynb 03_pronostico.ipynb 04_powerbi.ipynb
```

Los notebooks se ejecutan en orden: `01` genera las tablas que usan `02` y `03`.

## Metodología

- **Limpieza:** unidades comunes (millones de m³), verificación cruzada entre fuentes (diferencia mediana de 0 % entre las dos series de producción).
- **Análisis:** cada gráfico responde una pregunta y su título enuncia la conclusión.
- **Pronóstico:** cuatro modelos comparados con validación temporal (pronóstico en enero de cada año, 2016–2025, solo con datos anteriores), midiendo el error sobre el total del invierno.

## Limitaciones

- La producción informada es bruta: incluye gas consumido en los yacimientos y reinyectado, por lo que el excedente real es menor que el calculado.
- Un 8 % del consumo total no está asignado a ningún sector en la fuente.
- Las importaciones por punto de frontera solo están disponibles desde julio de 2025.
- No se incluyen datos de temperatura ni de capacidad de transporte.

## Origen del proyecto

El proyecto se inspira en un trabajo práctico grupal de la materia Introducción a la Ciencia de Datos (Tecnicatura en Ciencia de Datos e IA, 2026), que analizaba el mismo dataset de producción y consumo. Esta versión es individual y se rehízo desde cero: pregunta de investigación, fuentes adicionales, código, validación del pronóstico y conclusiones.

El código se desarrolló con asistencia de IA (Claude). Las preguntas, las decisiones de análisis y las conclusiones son del autor, y quedan registradas en [docs/BITACORA.md](docs/BITACORA.md).

## Autor

**Miguel Perpiñá** · Estudiante de Ciencia de Datos · Rosario, Argentina
