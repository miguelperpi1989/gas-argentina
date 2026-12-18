# Diccionario de datos

Bajados el 15/12/2026. Todos públicos (Secretaría de Energía / Ministerio de Economía).

| Archivo (`crudos/`) | Fuente | Período | Filas | Qué tiene | Uso |
|---|---|---|---|---|---|
| `actividad-gas.csv` | [datos.gob.ar · SSPM](https://datos.gob.ar/dataset/sspm-produccion-consumo-gas-natural) | 1996-01 → 2026-02 (consumo hasta 2026-01) | 362 | Producción y consumo total (millones de m³), consumo por sector (7) y por distribuidora (10) | Balance, sectores, invierno |
| `gas_shale_tight_total_pais.csv` | [SESCO · datos.energia.gob.ar](https://datos.energia.gob.ar/dataset/produccion-de-petroleo-y-gas-tablas-dinamicas) | 2009-01 → 2026-10 | 642 | Producción mensual por tipo: convencional, shale, tight (`cantidad_m3`, en la práctica **miles de m³**) | Peso de Vaca Muerta |
| `gas_shale_tight_por_yacimiento.csv` | SESCO | 2009-01 → 2026-10 | 801.759 | Lo mismo, por empresa, área/concesión, yacimiento, cuenca y provincia (`cantidad_mm3`) | Cuenca Neuquina, top empresas y áreas |
| `gas_importaciones.csv` | [Mediciones de Petróleo y Gas](https://datos.energia.gob.ar/dataset/producciones) | 2025-07 → 2026-12 (diario) | 1.392 | Volumen diario por punto de entrada: GNL Escobar, Bolivia (Juana Azurduy), Chile (Norandino) | Importaciones recientes |
| `gas_exportaciones.csv` | Mediciones de Petróleo y Gas | 2025-07 → 2026-12 (diario) | 8.479 | Volumen diario por punto de salida a Chile, Brasil, Uruguay y Bolivia | Exportaciones recientes |
| `gas_precios.csv` | [Precios de Gas Natural](https://datos.energia.gob.ar/dataset/precios-de-gas-natural) | 2019-01 → 2026-08 | 1.656 | Precio en boca de pozo (USD/MMBTU) por cuenca, tipo de contrato y destino | Contexto de precios (opcional) |

## Chequeos hechos
- Unidades: la producción de SESCO (dic-2025: 4.084.105 miles de m³) coincide con la de SSPM (~4.080 millones de m³/mes). Hay que dividir SESCO por 1.000 para unir.
- Peso no convencional (shale + tight) sobre la producción: 2 % en 2009 → 27 % en 2017 → 55 % en 2022 → **68 % en 2026**.
- El archivo por yacimiento pesa **113 MB**: supera el límite de GitHub (100 MB). No se sube; el notebook lo agrega y guarda una versión chica en `procesados/`.

## Huecos
- **Importaciones y exportaciones solo desde julio de 2025.** Para la historia (déficit 2008–2023, GNL, Bolivia) hay dos caminos: (a) estimar el saldo como consumo − producción con `actividad-gas.csv`; (b) sumar los Balances Energéticos Nacionales anuales (XLSX, [datos.energia.gob.ar](https://datos.energia.gob.ar/dataset/balances-energeticos)).
- Producción SSPM llega a 2026-02 y SESCO a 2026-10: definir corte común.
- Temperatura (SMN): todavía no.
