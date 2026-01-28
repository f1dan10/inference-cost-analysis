import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)

df = pd.read_csv("open_models_with_algos.csv")
df["Distill_Type"] = df["Distillation (Yes/No)"].str.strip()

def categorize(x):
    if pd.isna(x):
        return "NaN"
    x = x.lower()
    if "synthetic" in x:
        return "Yes_Synthetic"
    if "soft" in x or "hard" in x:
        return "Yes_SoftHard"
    return "No"

df["Distill_Category"] = df["Distill_Type"].apply(categorize)

print("\nCounts:")
print(df["Distill_Category"].value_counts())

numeric_cols = [
    "Training_Compute_FLOP",
    "Blended Price (3:1) USD/1M Tokens",
    "Input Price USD/1M Tokens",
    "Output Price USD/1M Tokens",

    # "Median Tokens/s",
    # "P95 Tokens/s",
    # "First Answer Token (s)",
    # "Reasoning Time (s)",

    # "Parameters",
    # "Known Active Parameters",

    # # Benchmark Scores
    # "MMLU-Pro (Reasoning & Knowledge)",
    # "GPQA Diamond (Scientific Reasoning)",
    # "Humanity's Last Exam (Reasoning & Knowledge)",
    # "LiveCodeBench (Coding)",
    # "HumanEval (Coding)",
    # "MATH-500 (Quantitative Reasoning)",
    # "AIME 2024 (Competition Math)",
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

avg = df.groupby("Distill_Category")[numeric_cols].mean()
median = df.groupby("Distill_Category")[numeric_cols].median()

print("\n\nMEAN:")
print(avg)

print("\n\nMEDIAN:")
print(median)

