import pandas as pd
import numpy as np

# Set the base directory for input/output
base_path = r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\Output_Python\in_one_file"

# Step 1: Load main data
df = pd.read_excel(f"{base_path}\\Rowdata_new.xlsx")

# Step 2: Calculate Trend Yield
m, b = np.polyfit(df['Year'], df['Yield'], 1)
df['Trend yield'] = df['Year'] * m + b
df['difference'] = df['Yield'] - df['Trend yield']

# Prepare ExcelWriter for single file output
output_file = f"{base_path}\\final_forecast_analysis.xlsx"
writer = pd.ExcelWriter(output_file, engine='openpyxl')

# Save the forecasted trend yield first sheet
df.to_excel(writer, sheet_name="Forecasted_Trend", index=False)

# Function to calculate Z, correlation and return dataframes
def process_variable(df, prefix, z0_col, z1_col):
    cols = [col for col in df.columns if col.startswith(prefix)]
    corr_values = {col: df['difference'].corr(df[col]) for col in cols}
    corr_df = pd.DataFrame([corr_values])
    df[z0_col] = df[cols].sum(axis=1)
    df[z1_col] = df[cols].multiply(corr_df.iloc[0], axis=1).sum(axis=1)
    return corr_df, df[[z0_col, z1_col]]

# Step 3: Individual Tmax, Tmin, Rainfall processing
corr_Tmax, z_Tmax = process_variable(df, "MaxT-", "Z10", "Z11")
corr_Tmin, z_Tmin = process_variable(df, "MinT-", "Z20", "Z21")
corr_Rain, z_Rain = process_variable(df, "RainT-", "Z30", "Z31")

# Save correlation sheets
corr_Tmax.to_excel(writer, sheet_name="Corr_Tmax", index=False)
corr_Tmin.to_excel(writer, sheet_name="Corr_Tmin", index=False)
corr_Rain.to_excel(writer, sheet_name="Corr_Rainfall", index=False)

# Step 4: Multiply MaxT * MinT
max_cols = sorted([col for col in df.columns if col.startswith("MaxT-") and "*" not in col])
min_cols = sorted([col for col in df.columns if col.startswith("MinT-") and "*" not in col])
assert len(max_cols) == len(min_cols), "Mismatch in MaxT and MinT column count"

mult_cols_1 = []
for max_col, min_col in zip(max_cols, min_cols):
    suffix = max_col.split("-")[1]
    new_col = f"MaxT-{suffix}*MinT-{suffix}"
    df[new_col] = df[max_col] * df[min_col]
    mult_cols_1.append(new_col)

corr_df1 = pd.DataFrame([{col: df['difference'].corr(df[col]) for col in mult_cols_1}])
df['Z120'] = df[mult_cols_1].sum(axis=1)
df['Z121'] = df[mult_cols_1].multiply(corr_df1.iloc[0], axis=1).sum(axis=1)

corr_df1.to_excel(writer, sheet_name="Corr_MaxT_MinT", index=False)

# Step 5: Multiply MaxT * RainT
rain_cols = sorted([col for col in df.columns if col.startswith("RainT-") and "*" not in col])
assert len(max_cols) == len(rain_cols), "Mismatch in MaxT and RainT column count"

mult_cols_2 = []
for max_col, rain_col in zip(max_cols, rain_cols):
    suffix = max_col.split("-")[1]
    new_col = f"MaxT-{suffix}*RainT-{suffix}"
    df[new_col] = df[max_col] * df[rain_col]
    mult_cols_2.append(new_col)

corr_df2 = pd.DataFrame([{col: df['difference'].corr(df[col]) for col in mult_cols_2}])
df['Z130'] = df[mult_cols_2].sum(axis=1)
df['Z131'] = df[mult_cols_2].multiply(corr_df2.iloc[0], axis=1).sum(axis=1)

corr_df2.to_excel(writer, sheet_name="Corr_MaxT_RainT", index=False)

# Step 6: Multiply MinT * RainT
assert len(min_cols) == len(rain_cols), "Mismatch in MinT and RainT column count"

mult_cols_3 = []
for min_col, rain_col in zip(min_cols, rain_cols):
    suffix = min_col.split("-")[1]
    new_col = f"MinT-{suffix}*RainT-{suffix}"
    df[new_col] = df[min_col] * df[rain_col]
    mult_cols_3.append(new_col)

corr_df3 = pd.DataFrame([{col: df['difference'].corr(df[col]) for col in mult_cols_3}])
df['Z230'] = df[mult_cols_3].sum(axis=1)
df['Z231'] = df[mult_cols_3].multiply(corr_df3.iloc[0], axis=1).sum(axis=1)

corr_df3.to_excel(writer, sheet_name="Corr_MinT_RainT", index=False)

# Step 7: Final full dataset with all new columns
df.to_excel(writer, sheet_name="Final_Data", index=False)

# Save and close writer
writer.close()

print("✅ All processing complete. All data saved in one Excel file with multiple sheets.")
