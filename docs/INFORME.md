# Informe: la paradoja del gas argentino

**Vaca Muerta: ¿Argentina se autoabastece de gas?**
Miguel Perpiñá · Borrador 1 · diciembre de 2026

> Las cifras de este informe salen de los notebooks `01`, `02` y `03`. Si cambian los datos, se vuelven a correr y se actualizan acá.

---

## Resumen ejecutivo

- **Del déficit al superávit.** La producción de gas cubría el 149 % del consumo en 2001, cayó al **97 % en 2013–2015** (déficit) y volvió al **121 % en 2025**.
- **Gracias a Vaca Muerta.** El gas no convencional pasó del **2 % de la producción en 2009 al 64 % en 2025**. La producción convencional cayó un 61 % en ese período: sin el shale, hoy el país importaría más de la mitad de su gas.
- **Concentrado.** Entre el 96 y el 100 % del no convencional sale de la cuenca Neuquina, y tres empresas (YPF, Tecpetrol y Pampa Energía) producen el 58 %.
- **Pero el invierno sigue siendo el problema.** Los hogares consumen **6 veces más gas en invierno que en verano**. En julio de 2025 la producción superó al consumo solo por un 12 %, contra 21 % en el promedio del año.
- **Exporta e importa a la vez.** En los últimos 12 meses salieron 2.860 MMm³ (sobre todo a Chile) y entraron 1.602 MMm³, casi todo GNL por barco en Escobar, concentrado entre mayo y agosto.
- **Pronóstico.** Para el invierno 2026 se esperan unos **4.723 MMm³** de consumo residencial (rango 4.274–5.089). El método más simple (promedio de los últimos 3 inviernos) fue el más preciso, con 4,8 % de error promedio.

**Conclusión:** Argentina ya se autoabastece de gas **en el año**, pero no **en el pico**. El desafío pasó de producir a transportar y almacenar.

---

## 1. Contexto y pregunta

Ver `FUNDAMENTACION.md` para la introducción, el marco teórico, los objetivos y las hipótesis.

**Pregunta:** ¿En qué medida el crecimiento de Vaca Muerta permitió que Argentina se autoabastezca de gas, y por qué el país sigue importando en invierno?

## 2. Datos y método

- 4 fuentes oficiales y públicas (ver `datos/DATOS.md`), unidas en una tabla mensual 1996–2026.
- Las dos fuentes de producción (Ministerio de Economía y Secretaría de Energía) coinciden: diferencia mediana de 0 % y máxima de 2,1 % en 206 meses.
- Todo el procesamiento está en tres notebooks reproducibles.

## 3. Resultados

### 3.1 Cobertura: del superávit al déficit y de vuelta

![Cobertura anual](../figuras/01_cobertura_anual.png)

| Año | Producción / consumo |
|---|---|
| 1996 | 131 % |
| 2001 | 149 % (máximo) |
| 2010 | 123 % |
| 2013 | 97 % |
| 2014 | 97 % (mínimo) |
| 2015 | 98 % |
| 2016 | 101 % |
| 2017 | 100 % |
| 2020 | 107 % |
| 2025 | 121 % |

Entre 2013 y 2017 la producción no alcanzó o apenas igualó al consumo.

### 3.2 Por qué dejó de alcanzar

![Producción y consumo](../figuras/01b_produccion_vs_consumo.png)

![Cambio por sector](../figuras/01c_cambio_por_sector.png)

La caída de la cobertura combina dos tendencias:

- **Oferta:** la producción alcanzó su máximo en 2004 (52.157 MMm³) y para 2014 había caído un 20 %.
- **Demanda:** entre 2001 y 2014 el consumo total creció un 33 %. Las centrales eléctricas aportaron el mayor aumento en volumen (+63 %, +5,6 mil MMm³), seguidas por los hogares (+50 %, +3,4 mil MMm³) y la industria (+33 %, +2,7 mil MMm³).

La bibliografía atribuye la caída de la producción a precios del gas en boca de pozo regulados por debajo de lo necesario para reinvertir después de 2002, combinados con la declinación natural de los yacimientos convencionales maduros (Barril y Navajas, 2011; CIEPE-UNSAM, 2013). Los mismos precios bajos estimularon la demanda. Este trabajo no mide la causalidad: los datos muestran qué cambió y la bibliografía propone por qué.

### 3.3 El peso de Vaca Muerta

![Producción por tipo](../figuras/02_produccion_por_tipo.png)

| Año | Convencional | Shale | Tight |
|---|---|---|---|
| 2009 | 98 % | 0 % | 2 % |
| 2015 | 83 % | 3 % | 15 % |
| 2020 | 57 % | 24 % | 19 % |
| 2025 | 36 % | 53 % | 11 % |

El tight creció primero (2012–2018). Desde 2018 el que crece es el shale.

### 3.4 Quién produce

![Empresas](../figuras/03_empresas.png)

YPF (27 %), Tecpetrol (18 %) y Pampa Energía (13 %) concentran el 58 % del no convencional en 2025.

### 3.5 El invierno

![Invierno](../figuras/04_invierno.png)

El consumo residencial pasa de unos 290 MMm³ en febrero a 1.743 MMm³ en julio. La producción sube en invierno, pero mucho menos.

### 3.6 Exportar e importar al mismo tiempo

![Comercio exterior](../figuras/05_comercio_exterior.png)

Las exportaciones a Chile salen todo el año por gasoductos del oeste y el sur. Las importaciones de GNL entran en Escobar, al lado del mayor centro de consumo, en los meses fríos.

### 3.7 Quién consume

![Sectores](../figuras/06_sectores.png)

Las centrales eléctricas usan el 35 % del gas; los hogares y comercios, el 33 %; la industria, el 27 %; el GNC, el 5 %. La composición se mantuvo bastante estable en 30 años.

### 3.8 Pronóstico del invierno

![Comparación de modelos](../figuras/07_comparacion_modelos.png)

| Modelo | Error promedio | Peor año | Sesgo |
|---|---|---|---|
| Promedio 3 años | 4,8 % | 10,5 % | 0,0 % |
| Holt-Winters | 5,6 % | 18,2 % | +3,6 % |
| Ingenuo estacional | 7,1 % | 13,6 % | −0,2 % |
| SARIMA | 9,4 % | 22,4 % | +9,4 % |

Validación temporal: pronóstico hecho en enero de cada año, de 2016 a 2025, solo con datos anteriores.

![Pronóstico invierno 2026](../figuras/08_pronostico_invierno.png)

## 4. Discusión

- **H1 (déficit y Vaca Muerta): se confirma en parte.** El no convencional explica la recuperación. El déficit, en cambio, no se explica solo por la caída de la producción (−20 % desde 2004): también influyó un aumento del consumo del 33 %, liderado por la generación eléctrica.
- **H2 (superávit anual no alcanza en invierno): se confirma.** El margen de julio es casi la mitad del anual, y en esos meses se importa GNL.
- **H3 (el problema es el transporte): es compatible con los datos, pero no se prueba.** Que se exporte desde el oeste y el sur mientras se importa en Buenos Aires apunta a una restricción geográfica. Para confirmarlo hacen falta datos de capacidad de gasoductos.
- **H4 (lo simple alcanza para pronosticar): se confirma.** El promedio de 3 años le ganó a Holt-Winters y a SARIMA.

## 5. Limitaciones

- La producción es bruta: el sobrante real es menor que el calculado.
- Un 8 % del consumo no está asignado a ningún sector.
- Importaciones y exportaciones por punto de frontera solo desde julio de 2025.
- Sin datos de temperatura ni de capacidad de transporte.

## 6. Próximos pasos

1. Sumar la temperatura del Servicio Meteorológico Nacional al pronóstico.
2. Sumar datos de capacidad de gasoductos para probar H3.
3. Reconstruir la historia de importaciones 2004–2025 con los Balances Energéticos Nacionales.
4. Tablero de Power BI con los indicadores principales.
5. Calcular una "producción disponible" (descontando consumo en yacimiento, reinyección y pérdidas) con los Balances Energéticos Nacionales.

## Referencias

- Barril, D. y Navajas, F. H. (2011). *What drove down natural gas production in Argentina?* MPRA Paper 35726. https://mpra.ub.uni-muenchen.de/35726
- CIEPE-UNSAM (2013). *Observatorio energético. Informe N.º 7: Gas natural.*
- U.S. Energy Information Administration (EIA). Análisis sobre la producción de gas de Argentina 2006–2014.
