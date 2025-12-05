import pandas as pd


def match_and_update():
    target_file = "2.xlsx"
    source_file = "名单.xlsx"

    print(f"Reading {target_file}...")
    df_target = pd.read_excel(target_file)

    print(f"Reading {source_file}...")
    df_source = pd.read_excel(source_file)

    # Clean and normalize ID columns to ensure matching works
    # "证件号码" in target, "身份证号" in source
    # Convert to string and strip whitespace
    df_target["证件号码"] = df_target["证件号码"].astype(str).str.strip()
    df_source["身份证号"] = df_source["身份证号"].astype(str).str.strip()

    print("Merging data...")
    # Left join to keep all records in 2.xlsx, matching on ID
    merged_df = pd.merge(
        df_target,
        df_source[["身份证号", "评估ID", "日期"]],
        left_on="证件号码",
        right_on="身份证号",
        how="left",
    )

    # Drop the redundant '身份证号' column from the source (since we have '证件号码')
    if "身份证号" in merged_df.columns:
        merged_df = merged_df.drop(columns=["身份证号"])

    print("Preview of merged data:")
    print(merged_df.head().to_string())

    print("Saving updated data to 3.xlsx...")
    merged_df.to_excel("3.xlsx", index=False)

    rows_original = len(df_target)
    rows_new = len(merged_df)
    if rows_new > rows_original:
        print(
            f"\nNote: Row count increased from {rows_original} to {rows_new}. Some IDs had multiple matches."
        )
    else:
        print(f"\nRow count remained {rows_new}.")

    print("Done.")


if __name__ == "__main__":
    match_and_update()
