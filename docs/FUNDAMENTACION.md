# Fundamentación del proyecto

**Vaca Muerta: ¿Argentina se autoabastece de gas?**
Análisis de la producción, el consumo y el comercio exterior de gas natural en Argentina (1996–2026)

Autor: Miguel Perpiñá · Versión: 1.0 (diciembre de 2026)

---

## 1. Introducción

El gas natural es la principal fuente de energía de Argentina: calefacciona hogares, mueve industrias, genera una gran parte de la electricidad y alimenta el parque de vehículos a GNC. Por eso, que el país tenga o no gas suficiente afecta a casi toda la economía: las tarifas, la balanza comercial, el costo de la electricidad y, en los inviernos más fríos, el abastecimiento a las industrias.

En los últimos treinta años, la historia del gas argentino tuvo tres etapas muy distintas. A fines de los noventa y principios de los 2000 el país producía mucho más de lo que consumía y exportaba a Chile. Después la producción convencional empezó a caer mientras el consumo seguía creciendo, y Argentina pasó a importar gas de Bolivia y gas natural licuado (GNL) por barco, a precios internacionales. Desde mediados de la década de 2010, el desarrollo del gas no convencional de la formación Vaca Muerta revirtió la caída y volvió a poner la producción por encima del consumo.

Sin embargo, el país todavía importa GNL todos los inviernos. Este proyecto busca entender esa aparente contradicción con datos públicos: **si en el año sobra gas, ¿por qué hace falta importarlo?**

## 2. Marco teórico

### 2.1 Gas convencional y no convencional

- **Gas convencional:** se encuentra acumulado en rocas porosas y permeables (reservorios), de donde fluye con relativa facilidad hacia el pozo.
- **Gas no convencional:** está atrapado en rocas de muy baja permeabilidad, por lo que no fluye solo. Requiere técnicas como la **perforación horizontal** y la **estimulación hidráulica** (*fracking*) para extraerlo. Se distinguen dos tipos:
  - **Shale gas** (gas de esquisto): está en la misma roca madre donde se generó.
  - **Tight gas** (gas de arenas compactas): está en arenas o areniscas muy poco permeables.

La Secretaría de Energía informa la producción separada en estas tres categorías (convencional, shale y tight), lo que permite medir el peso del no convencional.

### 2.2 Vaca Muerta

Vaca Muerta es una formación geológica de la **cuenca Neuquina** (principalmente en Neuquén, con extensiones en Río Negro, Mendoza y La Pampa). La Administración de Información Energética de Estados Unidos (EIA) estimó en 2013 unos 308 billones de pies cúbicos (TCF) de gas de shale técnicamente recuperable en la formación, y ubica a Argentina entre los cinco países con mayores recursos de shale del mundo (EIA, 2013; EIA, 2024). Su desarrollo a escala comercial comenzó con el acuerdo entre YPF y Chevron de julio de 2013 para el área Loma Campana (Chevron, 2013).

### 2.3 Cadena de valor del gas

El gas pasa por tres etapas, y un problema en cualquiera de ellas puede provocar faltantes aunque haya producción suficiente:

1. **Producción (upstream):** extracción en los yacimientos. Parte del gas extraído se consume en el propio yacimiento, se reinyecta o se pierde, por lo que la producción bruta es mayor que el gas efectivamente disponible.
2. **Transporte:** gasoductos troncales que llevan el gas desde las cuencas productoras (sobre todo la Neuquina) hasta los centros de consumo (Gran Buenos Aires, Litoral, Córdoba). Su **capacidad** es limitada: en los días de mayor demanda pueden ir llenos.
3. **Distribución:** las empresas distribuidoras llevan el gas a hogares, comercios, industrias y estaciones de GNC.

### 2.4 Estacionalidad de la demanda

El consumo de gas de los hogares depende fuertemente de la temperatura por el uso de calefacción. En Argentina el consumo residencial de invierno es varias veces mayor que el de verano. La producción, en cambio, no puede aumentar en la misma proporción de un mes a otro. Esta diferencia entre una oferta relativamente estable y una demanda muy estacional es central para entender por qué un país puede tener superávit anual y déficit en invierno.

### 2.5 Gas natural licuado (GNL)

El GNL es gas natural enfriado a unos −160 °C para reducir su volumen y transportarlo en barcos metaneros. Al llegar, se **regasifica** (vuelve a estado gaseoso) y se inyecta a la red. Es una forma flexible de cubrir picos de demanda, pero cara: se paga a precio internacional, que suele ser bastante más alto que el del gas local. En Argentina, la importación de GNL la gestiona la empresa estatal ENARSA, y en 2026 la única terminal de regasificación operativa es la de **Escobar** (Buenos Aires).

### 2.6 Autoabastecimiento y seguridad energética

Un país es **autoabastecido** en gas cuando su producción cubre su consumo. Conviene distinguir dos niveles:

- **Autoabastecimiento anual:** la producción del año supera al consumo del año.
- **Autoabastecimiento en el pico:** la oferta disponible en el lugar de consumo cubre la demanda en los días y meses de mayor consumo.

La **seguridad energética** requiere el segundo, no solo el primero. Esta distinción es la base de la pregunta de este proyecto.

### 2.7 Pronóstico de series de tiempo

Una serie de tiempo es una secuencia de datos ordenados en el tiempo (en este caso, el consumo mensual). Para pronosticarla se usan modelos que aprovechan su **tendencia** (si crece o baja) y su **estacionalidad** (patrones que se repiten cada año). En este trabajo se comparan métodos simples (repetir el año anterior, promediar los últimos años) con modelos estadísticos (Holt-Winters, SARIMA).

Para evaluarlos se usa **validación temporal**: se entrena cada modelo solo con datos anteriores a un momento dado y se compara su pronóstico con lo que pasó después. Así se evita el error de medir un modelo con los mismos datos con los que se ajustó, que hace que parezca mejor de lo que es.

## 3. Problema y pregunta de investigación

**Problema:** Argentina pasó de importar gas a producir más del que consume en el año, gracias a Vaca Muerta. Sin embargo, todavía importa GNL caro en invierno. El balance anual, que es la forma más común de presentar el tema, no alcanza para explicar esta situación.

**Pregunta general:** ¿En qué medida el crecimiento de Vaca Muerta permitió que Argentina se autoabastezca de gas, y por qué el país sigue importando en invierno?

**Preguntas específicas:**

1. ¿Cómo evolucionó la relación entre producción y consumo de gas entre 1996 y 2025? ¿En qué años hubo déficit?
1. b. ¿Qué parte de la caída de la cobertura se debió a la menor producción y qué parte al mayor consumo? ¿Qué sectores impulsaron el aumento del consumo?
2. ¿Qué peso tiene el gas no convencional en la producción y desde cuándo?
3. ¿Qué empresas y qué cuencas concentran esa producción?
4. ¿Cómo cambia el balance entre producción y consumo a lo largo del año?
5. ¿Cómo se explica que el país exporte e importe gas al mismo tiempo?
6. ¿Qué sectores consumen el gas y cómo cambió esa composición?
7. ¿Con qué precisión se puede pronosticar el consumo residencial del invierno?

## 4. Objetivos

### Objetivo general

Analizar la evolución de la producción, el consumo y el comercio exterior de gas natural en Argentina entre 1996 y 2026, para determinar el aporte de Vaca Muerta al autoabastecimiento y explicar la persistencia de las importaciones en invierno.

### Objetivos específicos

1. Construir una base de datos mensual unificada a partir de fuentes públicas oficiales, verificando su consistencia.
2. Medir la cobertura anual del consumo con producción local e identificar los períodos de déficit.
3. Cuantificar la participación del gas no convencional y su concentración por cuenca y por empresa.
4. Describir la estacionalidad del consumo y comparar el balance anual con el balance de los meses de invierno.
5. Analizar los flujos recientes de importación y exportación por origen y destino.
6. Comparar modelos de pronóstico del consumo residencial de invierno con validación temporal.
7. Comunicar los resultados en un informe, un tablero interactivo y un repositorio reproducible.

## 5. Hipótesis

- **H1.** El déficit de gas de 2013–2017 se explica por la caída de la producción convencional, y su reversión por el crecimiento del no convencional.
- **H1.b** La caída de la producción convencional se vincula con precios regulados que desalentaron la inversión y con la declinación de yacimientos maduros (Barril y Navajas, 2011).
- **H2.** El superávit anual no garantiza el abastecimiento en invierno: el pico de demanda residencial supera la oferta disponible en los centros de consumo.
- **H3.** La restricción principal en invierno ya no es la producción sino el transporte (capacidad de gasoductos) y la falta de almacenamiento.
- **H4.** Por la fuerte dependencia del clima, los métodos de pronóstico simples tienen un desempeño comparable al de modelos más complejos.

H3 no se puede probar del todo con los datos de este trabajo (no incluyen capacidad de gasoductos); se plantea como interpretación y línea futura.

## 6. Justificación

- **Relevancia económica:** las importaciones de GNL de invierno cuestan cientos de millones de dólares por año: en el invierno de 2024, ENARSA compró 28 cargamentos por unos USD 619 millones, y en 2023, 32 cargamentos por unos USD 1.367 millones (Río Negro, 2024), y su planificación depende de pronosticar bien la demanda.
- **Relevancia pública:** el tema está en el centro del debate energético argentino (inversiones en Vaca Muerta, nuevos gasoductos, exportación de GNL).
- **Aporte del trabajo:** integra fuentes que suelen analizarse por separado (consumo, producción por tipo, comercio exterior diario) y separa el balance anual del balance de invierno.
- **Reproducibilidad:** todos los datos son públicos y todo el procesamiento está en código abierto.

## 7. Alcance y limitaciones

- **Período:** 1996–2026 para producción y consumo; 2009–2026 para producción por tipo; julio 2025–diciembre 2026 para importaciones y exportaciones por punto de frontera.
- **Producción bruta:** incluye gas que no llega al mercado (consumo en yacimiento, reinyección), por lo que el sobrante calculado es un **máximo**.
- **Consumo por sector:** en promedio un 8 % del consumo total no está asignado a ningún sector en la fuente.
- **Sin datos de capacidad de transporte ni de temperatura** en esta versión.
- No se analizan precios ni tarifas en profundidad.

## 8. Metodología (resumen)

1. **Datos:** fuentes oficiales de la Secretaría de Energía y el Ministerio de Economía (ver `datos/DATOS.md`).
2. **Limpieza y unión** (`notebooks/01_limpieza.ipynb`): unidades comunes (millones de m³), verificación cruzada entre fuentes, tabla mensual única.
3. **Análisis exploratorio** (`notebooks/02_analisis.ipynb`): un gráfico y una conclusión por pregunta específica.
4. **Pronóstico** (`notebooks/03_pronostico.ipynb`): comparación de 4 modelos con validación temporal en 10 inviernos.
5. **Comunicación:** informe, tablero de Power BI y repositorio público.

Herramientas: Python (pandas, matplotlib, statsmodels), Jupyter, Power BI, Git.

## 9. Fuentes de datos

- Ministerio de Economía, Subsecretaría de Programación Macroeconómica. *Producción y consumo de gas natural.* datos.gob.ar.
- Secretaría de Energía. *Producción de Petróleo y Gas (SESCO), capítulo IV: tight y shale.* datos.energia.gob.ar.
- Secretaría de Energía. *Mediciones de Petróleo y Gas: importaciones y exportaciones de gas.* datos.energia.gob.ar.
- Secretaría de Energía. *Precios de Gas Natural.* datos.energia.gob.ar.
- Secretaría de Energía. Resolución 33/2026 (terminal de regasificación de Escobar).

## 10. Bibliografía

- Barril, D. y Navajas, F. H. (2011). *What drove down natural gas production in Argentina?* MPRA Paper 35726.
- CIEPE-UNSAM (2013). *Observatorio energético. Informe N.º 7: Gas natural.*

- Chevron (2013). *Chevron and YPF sign agreement to develop Vaca Muerta shale* (comunicado de prensa, 16 de julio de 2013).
- Río Negro (2024). *La gestión Milei pagará más de 600 millones de dólares en la importación de GNL.* https://www.rionegro.com.ar/energia/exclusivo-la-gestion-milei-pagara-mas-de-600-millones-de-dolares-en-la-importacion-de-gnl-3617675/
- U.S. Energy Information Administration (2013). *Technically Recoverable Shale Oil and Shale Gas Resources: Argentina.* https://www.eia.gov/analysis/studies/worldshalegas/pdf/Argentina_2013.pdf
- U.S. Energy Information Administration (2024). *Argentina's Vaca Muerta* (Today in Energy). https://www.eia.gov/todayinenergy/detail.php?id=63924
- Hyndman, R. J. y Athanasopoulos, G. *Forecasting: Principles and Practice* (referencia de pronóstico de series de tiempo y validación temporal).
