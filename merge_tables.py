import pandas as pd
from model_mapping import name_map

table_1 = pd.read_csv("given_csv/price_reduction_models.csv")
table_2 = pd.read_csv("given_csv/knowldge_distillation_comparison.csv")

table_1.columns = [c.replace('\n', ' ').strip() for c in table_1.columns]
table_2.columns = [c.replace('\n', ' ').strip() for c in table_2.columns]

open_models = table_1[table_1["License"] == "Open"].copy()

# for model in open_models["Model"]:
#     print(model)

open_models["Model_t2"] = open_models["Model"].map(name_map)

cols_from_t2 = [
    "Model Name",
    "Distillation (Yes/No)",
    "Synthetic Data Percentage",
    "Multiple Teacher",
    "Teacher Model",
    "Training Methods",
    "Base Model",
    "Model Architecture",
]

merged = open_models.merge(
    table_2[cols_from_t2],
    left_on="Model_t2",
    right_on="Model Name",
    how="left"
)

# drop columns that are entirely NA
merged = merged.dropna(axis=1, how="all")

desired_cols = [c for c in open_models.columns.tolist() + cols_from_t2 if c in merged.columns]

merged = merged[desired_cols]
merged = merged[merged.columns[:3].tolist() + merged.columns[-8:].tolist() + merged.columns[3:-9].tolist()]
merged.to_csv("open_models_with_algos.csv", index=False)
