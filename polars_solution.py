import polars as pl


# Úloha 1

print("--- ÚLOHA 1: Načtení dat ---")

df = pl.read_csv("physics_solar_panel_lab_dataset.csv", infer_schema_length=0)


print("Prvních 5 řádků:")
print(df.head(5))


print(f"\nDataset má {df.shape[0]} řádků a {df.shape[1]} sloupců.")
print("\nSchéma (datové typy):")
print(df.schema)


# Úloha 2

print("\n--- ÚLOHA 2: Čištění dat ---")

df_clean = (
    df
    .with_columns([
        pl.col("voltage_v").cast(pl.Float64, strict=False),
        pl.col("current_a").cast(pl.Float64, strict=False),
        pl.col("power_w").cast(pl.Float64, strict=False),
        pl.col("angle_deg").cast(pl.Float64, strict=False),
        pl.col("light_intensity_lux").cast(pl.Float64, strict=False),
        
        pl.col("timestamp").str.to_datetime(format="%Y-%m-%d %H:%M:%S", strict=False)
    ])
    .drop_nulls()
    .unique()
    .filter(
        (pl.col("voltage_v") >= 0) &
        (pl.col("current_a") >= 0) &
        (pl.col("power_w") >= 0) &
        (pl.col("angle_deg").is_between(0, 90))
    )
    .with_columns([
        pl.col("weather").str.to_lowercase().str.strip_chars().str.replace("suny", "sunny").str.replace("rof", "roof"),
        pl.col("environment").str.to_lowercase().str.strip_chars()
    ])
)

print(f"Po vyčištění zbylo {df_clean.shape[0]} řádků.")


# Úloha 3

print("\n--- ÚLOHA 3: Výpočet výkonu ---")
df_clean = df_clean.with_columns(
    (pl.col("voltage_v") * pl.col("current_a")).alias("power_calc")
)


df_clean = df_clean.with_columns(
    (pl.col("power_calc") - pl.col("power_w")).abs().alias("power_diff")
)
print("Ukázka rozdílu mezi naměřeným a vypočítaným výkonem:")
print(df_clean.select(["power_w", "power_calc", "power_diff"]).head(5))


# Úloha 4

print("\n--- ÚLOHA 4: Vliv úhlu ---")
angle_analysis = (
    df_clean
    .group_by("angle_deg")
    .agg(pl.col("power_w").mean().alias("avg_power_w"))
    .sort("avg_power_w", descending=True)
)
print(angle_analysis)


# Úloha 5

print("\n--- ÚLOHA 5: Vliv intenzity světla ---")
correlation = df_clean.select(pl.corr("light_intensity_lux", "power_w")).item()
print(f"Korelace mezi intenzitou světla a výkonem: {correlation:.4f}")


# Úloha 6

print("\n--- ÚLOHA 6: Porovnání prostředí ---")
env_analysis = (
    df_clean
    .group_by("environment")
    .agg(pl.col("power_w").mean().alias("avg_power_w"))
)
print(env_analysis)


# Úloha 7

print("\n--- ÚLOHA 7: Nejlepší podmínky ---")
best_conditions = df_clean.sort("power_w", descending=True).head(5)
print(best_conditions.select(["environment", "weather", "angle_deg", "light_intensity_lux", "power_w"]))


# Úloha 8

print("\n--- ÚLOHA 8: Anomálie ---")
anomalies = df_clean.filter(pl.col("power_w") > 10)
print(f"Nalezeno {anomalies.shape[0]} extrémních hodnot (výkon > 10 W).")


# Úloha 9 

print("\n--- ÚLOHA 9: Vlastní analýza (Porovnání panelů venku) ---")
if "panel_id" in df_clean.columns:
    panel_performance = (
        df_clean
        .filter((pl.col("environment") == "outdoor") & (pl.col("weather") == "sunny"))
        .group_by("panel_id")
        .agg(pl.col("power_w").mean().alias("avg_power_outdoor"))
        .sort("avg_power_outdoor", descending=True)
    )
    print(panel_performance)
else:
    print("Sloupec 'panel_id' nenalezen.")