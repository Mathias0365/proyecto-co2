# Análisis de Emisiones Globales de CO2 (1750-2024)

Análisis de datos histórico de las emisiones globales de dióxido de carbono (CO2), desde la Revolución Industrial hasta la actualidad, usando Python, Pandas y Matplotlib.

## 📊 Alcance del análisis

- **Evolución temporal** de las emisiones totales (1750-2024)
- **Composición por tipo de combustible**: carbón, petróleo, gas natural, cemento y gas flare
- **Emisiones per cápita** a lo largo del tiempo
- **Distribución por eras industriales**: Pre-industrial, Industrial temprano, Industrial tardío y Siglo XXI
- **Crecimiento por década** y tasa de variación anual
- **Comparativo 1950 vs 2024** de emisiones por fuente

## 🛠️ Tecnologías

- **Python 3**
- **Pandas**: limpieza, transformación y análisis de datos
- **Matplotlib**: 6 visualizaciones
- **SciPy**: suavizado de tendencias

## 📂 Estructura del proyecto

```
proyecto_co2/
├── analisis_co2.py              # Script principal del análisis
├── global.csv                   # Dataset original (Global Carbon Project / DataHub)
├── global_clean.csv             # Dataset limpio y transformado
├── 01_evolucion_temporal.png    # Evolución temporal de emisiones totales
├── 02_composicion_combustible.png # Composición por tipo de combustible
├── 03_percapita.png             # Emisiones per cápita
├── 04_distribucion_eras.png     # Distribución por eras industriales
├── 05_crecimiento_decadas.png   # Crecimiento por década
└── 06_comparacion_1950_2024.png # Comparativo 1950 vs 2024
```

## 🚀 Cómo ejecutar

```bash
pip install pandas matplotlib numpy scipy
python analisis_co2.py
```

## 📈 Insights clave

1. **Crecimiento exponencial**: las emisiones pasaron de ~3 Mt (1750) a más de 37,000 Mt (2024).
2. **Aceleración industrial**: el 80% de las emisiones históricas ocurrió después de 1950.
3. **Cambio en la mezcla energética**: el carbón dominó hasta 1950, el petróleo creció entre 1950-1980 y el gas natural ha ganado cuota desde 1990.
4. **COVID-19 (2020)**: caída temporal de emisiones, con recuperación rápida.

## 📄 Fuente de datos

Global Carbon Project vía DataHub.

---

*Proyecto de análisis de datos realizado con fines de aprendizaje y portafolio.*
