# Bitácora de decisiones

Registro de qué se decidió, por qué y qué alternativa se descartó. Sirve para defender el trabajo en una entrevista ("¿por qué hiciste X?").

| Fecha | Decisión | Por qué | Alternativa descartada |
|---|---|---|---|
| 15/12/2026 | Rehacer el proyecto de cero, con enfoque propio, en vez de pulir el TP grupal | Mostrarlo como trabajo propio y a nivel profesional | Publicar el TP del Grupo 29 |
| 15/12/2026 | Pregunta: "¿Argentina se autoabastece de gas?" con eje en Vaca Muerta | Pregunta de negocio clara y actual; más fácil de contar que "analizar el balance" | Pronóstico de demanda como eje principal (queda como cierre) |
| 15/12/2026 | Sumar producción por tipo (SESCO), comercio exterior y precios | El dataset del TP no permite medir el peso del shale ni las importaciones | Usar solo el dataset del TP |
| 15/12/2026 | Unidad común: millones de m³ por mes | Es la unidad de la fuente principal y la más fácil de leer | m³/día o miles de m³ |
| 15/12/2026 | Dividir SESCO por 1.000 | Su columna dice m³, pero el cruce con SSPM muestra que son miles de m³ (diferencia mediana 0 %) | Tomar la etiqueta literal |
| 15/12/2026 | Usar `consumo_total` para el balance y los sectores solo para la mezcla | En promedio un 8 % del total no está asignado a ningún sector | Sumar sectores como consumo |
| 15/12/2026 | No subir el archivo por yacimiento (113 MB) | Supera el límite de GitHub (100 MB); se guarda una versión resumida | Git LFS |
| 15/12/2026 | Saldo estimado = producción − consumo, como tendencia y no como cifra exacta | No hay serie larga de importaciones; la producción es bruta | Dejar la historia sin estimar |
| 15/12/2026 | Analizar la paradoja del invierno (exportar e importar a la vez) como eje del notebook 02 | Es el hallazgo más original y lo que no muestra el balance anual | Quedarse en el balance anual |
| 15/12/2026 | Títulos de gráficos con la conclusión, no con la descripción | Un reclutador lee el título y entiende el hallazgo sin leer el texto | Títulos descriptivos ("Producción por año") |
| 15/12/2026 | Paleta validada para daltonismo y etiquetas directas | Accesibilidad y lectura rápida | Colores por defecto de matplotlib |
| 15/12/2026 | Validación temporal del pronóstico (enero de cada año, 2016–2025) | Medir con datos no vistos; el TP medía el R² sobre los mismos datos de entrenamiento | Train/test aleatorio o R² sobre entrenamiento |
| 15/12/2026 | Medir el error sobre el total del invierno (jun–ago) | Es lo que importa para planificar compras de GNL | Error mes a mes de todo el año |
| 15/12/2026 | Comparar contra modelos simples (ingenuo, promedio 3 años) | Un modelo complejo solo se justifica si les gana; el promedio de 3 años terminó ganando | Presentar solo el modelo complejo |
| 15/12/2026 | Agregar la sección "¿Por qué dejó de alcanzar el gas?" (oferta contra demanda, cambio por sector 2001–2014) | La cobertura cae por dos motivos a la vez; separarlos evita atribuirle todo a la producción | Explicar solo con bibliografía, sin datos |
| 15/12/2026 | Comparar 2001 (máxima cobertura) con 2014 (mínima) | Son los extremos del ciclo; muestran el cambio completo | Comparar con 2004 (pico de producción) |
| 15/12/2026 | Las causas de política pública se citan de la bibliografía, no se "prueban" | Los datos no permiten medir causalidad | Afirmar causas sin fuente |
| 16/12/2026 | Tablero nuevo en Power BI con modelo estrella (calendario + 7 tablas de hechos en formato largo) | Es la estructura estándar que se espera de un analista; facilita filtros y medidas | Reutilizar el tablero de ICARO (otro enfoque, una sola tabla ancha) |
| 16/12/2026 | Pasar los datos a Power BI en Excel en vez de CSV | Evita errores de separador decimal con configuración regional en español | CSV con cambio de configuración regional en Power Query |
| 16/12/2026 | Mismo tema de colores que los gráficos de Python | Identidad visual única en todo el proyecto | Tema oscuro del tablero anterior |
| 16/12/2026 | Limpiar nombres de empresas con una función común (`src/nombres.py`) y unificar razones sociales de una misma empresa (Vista, CGC, Pan American) | Nombres legibles y totales correctos por empresa en el análisis y en Power BI | Limpiar cada notebook por separado |
