import pandas as pd


def inspect_excel(file_path):
    print(f"--- Inspecting {file_path} ---")
    try:
        df = pd.read_excel(file_path, nrows=5)
        print(df.to_string())
        print("\nColumns:", df.columns.tolist())
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
    print("\n")


inspect_excel("2.xlsx")
inspect_excel("名单.xlsx")
