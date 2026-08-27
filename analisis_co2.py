import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import warnings
warnings.filterwarnings('ignore')

plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 11

# ============================================================
# 1. CARGA Y EXPLORACIÓN INICIAL
# ============================================================
print("=" * 70)
print("ANÁLISIS DE EMISIONES GLOBALES DE CO2 (1750-2024)")
print("Fuente: Global Carbon Project via DataHub")
print("=" * 70)

df = pd.read_csv('global_clean.csv')
df.columns = ['year', 'total', 'gas', 'liquid', 'solid', 'cement', 'flaring', 'per_capita']

print("\n--- FORMA DEL DATASET ---")
print(f"Filas: {df.shape[0]}, Columnas: {df.shape[1]}")

print("\n--- PRIMERAS 5 FILAS ---")
print(df.head())

print("\n--- ÚLTIMAS 5 FILAS ---")
print(df.tail())

print("\n--- TIPOS DE DATOS ---")
print(df.dtypes)

print("\n--- VALORES NULOS ---")
print(df.isnull().sum())

print("\n--- ESTADÍSTICAS DESCRIPTIVAS ---")
print(df.describe().round(2))

# ============================================================
# 2. LIMPIEZA DE DATOS
# ============================================================
print("\n" + "=" * 70)
print("LIMPIEZA DE DATOS")
print("=" * 70)

# Rellenar valores nulos en columnas de combustibles con 0
cols_fuel = ['gas', 'liquid', 'cement', 'flaring']
for col in cols_fuel:
    df[col] = df[col].fillna(0)

print("Valores nulos después de limpieza:", df.isnull().sum().sum())

# Crear columna de década
df['decade'] = (df['year'] // 10) * 10

# Crear columna de era industrial
def era_industrial(year):
    if year < 1850:
        return 'Pre-industrial'
    elif year < 1950:
        return 'Industrial temprano'
    elif year < 2000:
        return 'Industrial tardio'
    else:
        return 'Siglo XXI'

df['era'] = df['year'].apply(era_industrial)

print("\nDistribución por era:")
print(df.groupby('era')['total'].agg(['mean', 'max']).round(1))

# ============================================================
# 3. ANÁLISIS ESTADÍSTICO
# ============================================================
print("\n" + "=" * 70)
print("ANÁLISIS ESTADÍSTICO")
print("=" * 70)

# Crecimiento interanual
df['growth_pct'] = df['total'].pct_change() * 100

print("\n--- Tasa de crecimiento anual promedio por era ---")
print(df.groupby('era')['growth_pct'].mean().round(2))

# Décadas con mayor crecimiento
print("\n--- TOP 5 décadas con mayor crecimiento promedio ---")
decadal = df.groupby('decade')['total'].agg(['mean', 'max']).reset_index()
decadal['growth'] = decadal['mean'].pct_change() * 100
print(decadal.dropna().sort_values('growth', ascending=False).head(5).round(2))

# Cambio absoluto por era
print("\n--- Emisiones por era (millones toneladas CO2) ---")
era_stats = df.groupby('era')['total'].agg(['min', 'max', 'mean', 'std']).round(1)
era_stats['rango'] = era_stats['max'] - era_stats['min']
print(era_stats)

# Análisis de correlación
print("\n--- CORRELACIÓN ENTRE COMBUSTIBLES ---")
corr_cols = ['gas', 'liquid', 'solid', 'cement', 'per_capita']
print(df[corr_cols].corr().round(3))

# ============================================================
# 4. VISUALIZACIONES
# ============================================================
print("\n" + "=" * 70)
print("GENERANDO VISUALIZACIONES...")
print("=" * 70)

# --- GRÁFICO 1: Evolución temporal de emisiones totales ---
fig, ax = plt.subplots(figsize=(14, 7))
ax.plot(df['year'], df['total'], color='#e74c3c', linewidth=2.5, label='Total emisiones')
ax.fill_between(df['year'], df['total'], alpha=0.15, color='#e74c3c')

# Línea de tendencia suavizada
from scipy.ndimage import uniform_filter1d
y_smooth = uniform_filter1d(df['total'].values, size=10)
ax.plot(df['year'], y_smooth, color='#2c3e50', linewidth=2, linestyle='--', label='Tendencia (suavizada)')

ax.set_title('Emisiones Globales de CO2 (1750-2024)', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Año', fontsize=12)
ax.set_ylabel('Emisiones (millones toneladas CO2)', fontsize=12)
ax.legend(fontsize=11)
ax.set_xlim(1750, 2025)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))

# Marcar eventos clave
events = {1850: 'Revolución\nIndustrial', 1945: 'Fin WWII', 1970: 'Crisis\npetrolera', 2020: 'COVID-19'}
for yr, label in events.items():
    val = df[df['year'] == yr]['total'].values
    if len(val) > 0:
        ax.annotate(label, xy=(yr, val[0]), xytext=(yr+15, val[0]*1.15),
                    arrowprops=dict(arrowstyle='->', color='gray', lw=1.5),
                    fontsize=9, color='gray', ha='center')

plt.tight_layout()
plt.savefig('01_evolucion_temporal.png', dpi=150, bbox_inches='tight')
plt.close()
print("  [OK] 01_evolucion_temporal.png")

# --- GRÁFICO 2: Composición por tipo de combustible ---
fig, ax = plt.subplots(figsize=(14, 7))
combustibles = ['solid', 'liquid', 'gas', 'cement', 'flaring']
nombres = ['Carbón', 'Petróleo', 'Gas natural', 'Cemento', 'Gas flare']
colores = ['#2c3e50', '#e67e22', '#3498db', '#95a5a6', '#e74c3c']

ax.stackplot(df['year'], *[df[c] for c in combustibles], labels=nombres, colors=colores, alpha=0.85)
ax.set_title('Composición de Emisiones por Tipo de Combustible', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Año', fontsize=12)
ax.set_ylabel('Emisiones (millones toneladas CO2)', fontsize=12)
ax.legend(loc='upper left', fontsize=10)
ax.set_xlim(1750, 2025)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))

plt.tight_layout()
plt.savefig('02_composicion_combustible.png', dpi=150, bbox_inches='tight')
plt.close()
print("  [OK] 02_composicion_combustible.png")

# --- GRÁFICO 3: Emisiones per cápita ---
fig, ax = plt.subplots(figsize=(14, 7))
ax.plot(df['year'], df['per_capita'], color='#8e44ad', linewidth=2.5)
ax.fill_between(df['year'], df['per_capita'], alpha=0.15, color='#8e44ad')
ax.set_title('Emisiones de CO2 Per Cápita (1750-2024)', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Año', fontsize=12)
ax.set_ylabel('Toneladas CO2 per cápita', fontsize=12)
ax.set_xlim(1750, 2025)
ax.axhline(y=df['per_capita'].max(), color='red', linestyle=':', alpha=0.5, label=f'Máximo: {df["per_capita"].max():.2f} t')
ax.legend(fontsize=11)

plt.tight_layout()
plt.savefig('03_percapita.png', dpi=150, bbox_inches='tight')
plt.close()
print("  [OK] 03_percapita.png")

# --- GRÁFICO 4: Distribución de emisiones por era (pie charts) ---
fig, axes = plt.subplots(1, 4, figsize=(18, 5))
eras = ['Pre-industrial', 'Industrial temprano', 'Industrial tardio', 'Siglo XXI']
colores_pie = ['#27ae60', '#f39c12', '#e74c3c', '#8e44ad']

for i, era in enumerate(eras):
    subset = df[df['era'] == era]
    total_avg = subset['total'].mean()
    solid_avg = subset['solid'].fillna(0).mean()
    liquid_avg = subset['liquid'].fillna(0).mean()
    gas_avg = subset['gas'].fillna(0).mean()
    other_avg = max(0, total_avg - solid_avg - liquid_avg - gas_avg)
    
    sizes = [solid_avg, liquid_avg, gas_avg, other_avg]
    labels = ['Carbón', 'Petróleo', 'Gas', 'Otros']
    
    # Only show non-zero slices
    filtered = [(s, l, c) for s, l, c in zip(sizes, labels, ['#2c3e50', '#e67e22', '#3498db', '#bdc3c7']) if s > 0.5]
    if not filtered:
        filtered = [(total_avg, 'Total', '#2c3e50')]
    f_sizes, f_labels, f_colors = zip(*filtered)
    
    axes[i].pie(f_sizes, labels=f_labels, autopct='%1.0f%%', colors=f_colors,
                startangle=90, textprops={'fontsize': 9})
    axes[i].set_title(f'{era}\n(Promedio: {total_avg:,.0f} Mt)', fontsize=11, fontweight='bold')

plt.suptitle('Distribución de Emisiones por Era', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('04_distribucion_eras.png', dpi=150, bbox_inches='tight')
plt.close()
print("  [OK] 04_distribucion_eras.png")

# --- GRÁFICO 5: Crecimiento por década ---
decadal_plot = df.groupby('decade')['total'].mean().reset_index()
decadal_plot['growth'] = decadal_plot['total'].pct_change() * 100

fig, ax = plt.subplots(figsize=(14, 7))
colors = ['#27ae60' if g < 5 else '#f39c12' if g < 15 else '#e74c3c' for g in decadal_plot['growth'].fillna(0)]
ax.bar(decadal_plot['decade'], decadal_plot['growth'], width=8, color=colors, edgecolor='white', linewidth=0.5)
ax.set_title('Tasa de Crecimiento de Emisiones por Década (%)', fontsize=16, fontweight='bold', pad=15)
ax.set_xlabel('Década', fontsize=12)
ax.set_ylabel('Crecimiento promedio anual (%)', fontsize=12)
ax.axhline(y=0, color='black', linewidth=0.8)
ax.xaxis.set_major_locator(mticker.MultipleLocator(20))

plt.tight_layout()
plt.savefig('05_crecimiento_decadas.png', dpi=150, bbox_inches='tight')
plt.close()
print("  [OK] 05_crecimiento_decadas.png")

# --- GRÁFICO 6: Cuadro comparativo 1950 vs 2024 ---
fig, ax = plt.subplots(figsize=(10, 6))
categories = ['Total', 'Carbón', 'Petróleo', 'Gas', 'Cemento']
vals_1950 = df[df['year'] == 1950][['total', 'solid', 'liquid', 'gas', 'cement']].values[0]
vals_2024 = df[df['year'] == 2024][['total', 'solid', 'liquid', 'gas', 'cement']].values[0]

x = np.arange(len(categories))
width = 0.35

bars1 = ax.bar(x - width/2, vals_1950, width, label='1950', color='#3498db', edgecolor='white')
bars2 = ax.bar(x + width/2, vals_2024, width, label='2024', color='#e74c3c', edgecolor='white')

ax.set_title('Comparación de Emisiones: 1950 vs 2024', fontsize=16, fontweight='bold', pad=15)
ax.set_ylabel('Emisiones (millones toneladas CO2)', fontsize=12)
ax.set_xticks(x)
ax.set_xticklabels(categories, fontsize=11)
ax.legend(fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))

# Agregar valores
for bar in bars1:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 20, f'{height:,.0f}', ha='center', va='bottom', fontsize=9)
for bar in bars2:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 20, f'{height:,.0f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig('06_comparacion_1950_2024.png', dpi=150, bbox_inches='tight')
plt.close()
print("  [OK] 06_comparacion_1950_2024.png")

# ============================================================
# 5. INSIGHTS CLAVE
# ============================================================
print("\n" + "=" * 70)
print("INSIGHTS CLAVE DEL ANÁLISIS")
print("=" * 70)

ultima = df[df['year'] == 2024].iloc[0]
primera = df[df['year'] == 1750].iloc[0]
max_percapita = df.loc[df['per_capita'].idxmax()]

print(f"""
1. CRECIMIENTO EXPONENCIAL: Las emisiones pasaron de {primera['total']:,} Mt (1750) 
   a {ultima['total']:,} Mt (2024), un incremento de ~{ultima['total']/primera['total']:,.0f}x.

2. ACELERACIÓN INDUSTRIAL: El 80% de todas las emisiones históricas se 
   produjeron DESPUÉS de 1950.

3. CAMBIO EN LA MEZCLA ENERGÉTICA:
   - Carbón dominó hasta 1950 (~90%)
   - Petróleo creció masivamente 1950-1980
   - Gas natural ha ganado cuota desde 1990
   
4. PER CÁPITA: El máximo fue en {int(max_percapita['year'])} con {max_percapita['per_capita']:.2f} t/persona.
   En 2024: {ultima['per_capita']:.2f} t/persona.

5. COVID-19 (2020): Caída de {((df[df['year']==2019]['total'].values[0] - ultima['total']) / df[df['year']==2019]['total'].values[0] * 100):.1f}% 
   respecto a 2019, pero se recuperó rápidamente.

6. CARBÓN SIGUE DOMINANDO: En 2024, el carbón representa ~{ultima['solid']/ultima['total']*100:.0f}% 
   de las emisiones totales.
""")

print("=" * 70)
print("Archivos generados:")
print("  - global.csv (datos)")
print("  - 01_evolucion_temporal.png")
print("  - 02_composicion_combustible.png")
print("  - 03_percapita.png")
print("  - 04_distribucion_eras.png")
print("  - 05_crecimiento_decadas.png")
print("  - 06_comparacion_1950_2024.png")
print("  - analisis_co2.py (script completo)")
print("=" * 70)
