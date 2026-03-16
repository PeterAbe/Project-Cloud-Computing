import pandas as pd

def load_dataset(path):
    print("Loading dataset...")

    df = pd.read_csv(path, low_memory=False)

    print("Dataset loaded.")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    return df