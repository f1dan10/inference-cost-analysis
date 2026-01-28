import pandas as pd

df = pd.read_csv("open_models_with_algos.csv")

# --- pick the same numeric cols you used before ---
numeric_cols = [
    "Training_Compute_FLOP",
    "Blended Price (3:1) USD/1M Tokens",
    "Input Price\nUSD/1M Tokens",
    "Output Price\nUSD/1M Tokens",
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# --- categorize architecture: MoE vs Dense/Other ---
def arch_cat(x):
    if pd.isna(x):
        return "NaN"
    x = str(x).lower()
    if "moe" in x:
        return "MoE"
    if "dense" in x:
        return "Dense"
    return "Other"

df["Arch_Category"] = df["Model Architecture"].apply(arch_cat)

print("\nCounts:")
print(df["Arch_Category"].value_counts())

avg_arch = df.groupby("Arch_Category")[numeric_cols].mean()
median_arch = df.groupby("Arch_Category")[numeric_cols].median()

print("\n\nMEAN (by architecture):")
print(avg_arch.to_string())

print("\n\nMEDIAN (by architecture):")
print(median_arch.to_string())
