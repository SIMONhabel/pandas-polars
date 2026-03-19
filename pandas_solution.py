import pandas as pd
import numpy as np

# Úloha 1 

print("--- ÚLOHA 1: Načtení dat ---")
df = pd.read_csv('physics_solar_panel_lab_dataset.csv')

print("Prvních 5 řádků:")
print(df.head())
print("\nZákladní informace o datasetu:")
print(df.info())


rows, cols = df.shape
print(f"\nDataset má {rows} řádků a {cols} sloupců.\n")



# Úloha 2

print("--- ÚLOHA 2: Čištění dat ---")

df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')

numeric_cols = ['voltage_v', 'current_a', 'power_w', 'light_intensity_lux', 'angle_deg']
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')


df = df[(df['voltage_v'] >= 0) & (df['current_a'] >= 0) & (df['power_w'] >= 0)]

df = df[(df['angle_deg'] >= 0) & (df['angle_deg'] <= 90)]


df = df.dropna()
df = df.drop_duplicates()


if 'weather' in df.columns:
    df['weather'] = df['weather'].str.strip().str.lower().replace({'suny': 'sunny', 'rof': 'roof'})
if 'environment' in df.columns: 
    df['environment'] = df['environment'].str.strip().str.lower()

print(f"Po vyčištění má dataset {df.shape[0]} řádků.\n")


# Úloha 3 

print("--- ÚLOHA 3: Výpočet výkonu ---")

df['power_calc'] = df['voltage_v'] * df['current_a']

df['power_diff'] = abs(df['power_calc'] - df['power_w'])
max_diff = df['power_diff'].max()
print(f"Maximální rozdíl mezi vypočítaným a naměřeným výkonem je: {max_diff:.4f} W.\n")


# Úloha 4

print("--- ÚLOHA 4: Vliv úhlu ---")

angle_analysis = df.groupby('angle_deg')['power_w'].mean().reset_index()
print(angle_analysis.sort_values(by='power_w', ascending=False).head())
print()

# Úloha 5

print("--- ÚLOHA 5: Vliv intenzity světla ---")
# Korelace mezi luxy a výkonem
correlation = df['light_intensity_lux'].corr(df['power_w'])
print(f"Korelace mezi intenzitou světla a výkonem je: {correlation:.4f}\n")


# Úloha 6

print("--- ÚLOHA 6: Porovnání prostředí ---")

if 'environment' in df.columns:
    env_analysis = df.groupby('environment')['power_w'].mean().reset_index()
    print(env_analysis)
print()

# Úloha 7

print("--- ÚLOHA 7: Nejlepší podmínky ---")

best_row = df.loc[df['power_w'].idxmax()]
print("Kombinace pro nejvyšší výkon:")
print(best_row[['panel_id', 'angle_deg', 'environment', 'power_w'] if 'panel_id' in df.columns else ['angle_deg', 'power_w']])
print()


# Úloha 8

print("--- ÚLOHA 8: Anomálie ---")

power_threshold = df['power_w'].quantile(0.99)
lux_threshold = df['light_intensity_lux'].quantile(0.99)

anomalies = df[(df['power_w'] > power_threshold) | (df['light_intensity_lux'] > lux_threshold)]
print(f"Nalezeno {len(anomalies)} podezřelých řádků (extrémní výkon nad {power_threshold:.2f} W nebo světlo nad {lux_threshold:.2f} lux).")
print()



# Úloha 9

print("--- ÚLOHA 9: Vlastní analýza (Vliv teploty na výkon) ---")
if 'temperature_c' in df.columns:
    
    df['temp_category'] = pd.qcut(df['temperature_c'], q=3, labels=['Nízká', 'Střední', 'Vysoká'])
    temp_analysis = df.groupby('temp_category')['power_w'].mean().reset_index()
    print(temp_analysis)
else:
    print("Sloupec s teplotou nenalezen, nelze provést analýzu.")