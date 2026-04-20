
import pandas as pd
import numpy as np

# Step 1: Load your Excel file
df = pd.read_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\Rowdata.xlsx")  # Replace with actual filename

# Step 2: Calculate Trend yield using linear regression
m, b = np.polyfit(df['Year'], df['Yield'], 1)
df['Trend yield'] = df['Year'] * m + b

# Step 3: Calculate difference (actual - trend)
df['difference'] = df['Yield'] - df['Trend yield']

# Step 4: Save to a new Excel file
df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\forecasted_trend_yield.xlsx", index=False)

print("✅ Forecast complete. Saved as 'forecast_result.xlsx'")





############ --------------------Tmax Process ----------------###############
import pandas as pd
import numpy as np

# Load Excel file
df = pd.read_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\forecasted_trend_yield.xlsx")  # Replace with your actual Excel file name

# Calculate Trend yield
m, b = np.polyfit(df['Year'], df['Yield'], 1)
df['Trend yield'] = df['Year'] * m + b

# Calculate difference
df['difference'] = df['Yield'] - df['Trend yield']

# Get MaxT columns
maxt_cols = [col for col in df.columns if col.startswith("MaxT-")]

# Calculate correlation of each MaxT column with difference
corr_values = {col: df['difference'].corr(df[col]) for col in maxt_cols}
corr_df = pd.DataFrame([corr_values])  # One row, many columns

# Save corrTmax to separate file
corr_df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\with_forecast_corr.xlsx", index=False)

# Calculate Z10 and Z11
df['Z10'] = df[maxt_cols].sum(axis=1)
corr_series = corr_df.iloc[0]  # correlation row as Series
df['Z11'] = df[maxt_cols].multiply(corr_series).sum(axis=1)

# Save main file
df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\output_with_forecast_corr.xlsx", index=False)

print("✅ Saved:")
print("- Z10 & Z11 with full data to 'final_yield_with_trend_and_z_values.xlsx'")
print("- corrTmax values to 'corrTmax_values.xlsx'")



############ --------------------Tmin Process ----------------###############
import pandas as pd
import numpy as np

# Load Excel file
df = pd.read_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\forecasted_trend_yield.xlsx")  # Replace with your actual Excel file name

# Calculate Trend yield
m, b = np.polyfit(df['Year'], df['Yield'], 1)
df['Trend yield'] = df['Year'] * m + b

# Calculate difference
df['difference'] = df['Yield'] - df['Trend yield']

# Get MaxT columns
maxt_cols = [col for col in df.columns if col.startswith("MinT-")]

# Calculate correlation of each MaxT column with difference
corr_values = {col: df['difference'].corr(df[col]) for col in maxt_cols}
corr_df = pd.DataFrame([corr_values])  # One row, many columns

# Save corrTmax to separate file
corr_df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\with_forecast_corr_Tmin.xlsx", index=False)

# Calculate Z10 and Z11
df['Z20'] = df[maxt_cols].sum(axis=1)
corr_series = corr_df.iloc[0]  # correlation row as Series
df['Z21'] = df[maxt_cols].multiply(corr_series).sum(axis=1)

# Save main file
df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\output_with_forecast_corr_Z20_Z21.xlsx", index=False)

print("✅ Saved:")
print("- Z20 & Z21 with full data to 'final_yield_with_trend_and_z_values.xlsx'")
print("- corrTmax values to 'corrTmin_values.xlsx'")



############ --------------------Rainfall Process ----------------###############
import pandas as pd
import numpy as np

# Load Excel file
df = pd.read_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\forecasted_trend_yield.xlsx")  # Replace with your actual Excel file name

# Calculate Trend yield
m, b = np.polyfit(df['Year'], df['Yield'], 1)
df['Trend yield'] = df['Year'] * m + b

# Calculate difference
df['difference'] = df['Yield'] - df['Trend yield']

# Get MaxT columns
maxt_cols = [col for col in df.columns if col.startswith("RainT-")]

# Calculate correlation of each MaxT column with difference
corr_values = {col: df['difference'].corr(df[col]) for col in maxt_cols}
corr_df = pd.DataFrame([corr_values])  # One row, many columns

# Save corrTmax to separate file
corr_df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\with_forecast_corr_Rainfall.xlsx", index=False)

# Calculate Z10 and Z11
df['Z30'] = df[maxt_cols].sum(axis=1)
corr_series = corr_df.iloc[0]  # correlation row as Series
df['Z31'] = df[maxt_cols].multiply(corr_series).sum(axis=1)

# Save main file
df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\output_with_forecast_corr_Z30_Z31.xlsx", index=False)

print("✅ Saved:")
print("- Z30 & Z31 with full data to 'final_yield_with_trend_and_z_values.xlsx'")
print("- corrTmax values to 'corrRainT-values.xlsx'")


###########----------------------------Multiply with Tmax and Tmin -----------------###############
import pandas as pd
import numpy as np

# Load Excel file
df = pd.read_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\forecasted_trend_yield.xlsx")

# Step 1: Multiply MaxT-* and MinT-* columns
max_cols = sorted([col for col in df.columns if col.startswith("MaxT-") and "*" not in col])
min_cols = sorted([col for col in df.columns if col.startswith("MinT-") and "*" not in col])

# Ensure lengths match
assert len(max_cols) == len(min_cols), "Mismatch in MaxT and MinT column count"

# Multiply corresponding MaxT and MinT columns and add to DataFrame
mult_cols = []
for max_col, min_col in zip(max_cols, min_cols):
    suffix = max_col.split("-")[1]
    new_col = f"MaxT-{suffix}*MinT-{suffix}"
    df[new_col] = df[max_col] * df[min_col]
    mult_cols.append(new_col)

# Step 2: Calculate Trend yield
m, b = np.polyfit(df['Year'], df['Yield'], 1)
df['Trend yield'] = df['Year'] * m + b

# Step 3: Calculate difference
df['difference'] = df['Yield'] - df['Trend yield']

# Step 4: Correlation of multiplied columns with 'difference'
corr_values = {col: df['difference'].corr(df[col]) for col in mult_cols}
corr_df = pd.DataFrame([corr_values])  # Single row

# Save correlation to file
corr_df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\with_forecast_corr_Max_Min222222.xlsx", index=False)

# Step 5: Calculate Z30 and Z31
df['Z120'] = df[mult_cols].sum(axis=1)
df['Z121'] = df[mult_cols].multiply(corr_df.iloc[0], axis=1).sum(axis=1)

# Step 6: Save final DataFrame
df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\output_with_forecast_corr_Z120_Z121.xlsx", index=False)

print("✅ All steps completed. Files saved successfully.")


###########----------------------------Multiply with Tmax and Rainfall -----------------###############
import pandas as pd
import numpy as np

# Load Excel file
df = pd.read_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\forecasted_trend_yield.xlsx")

# Step 1: Multiply MaxT-* and MinT-* columns
max_cols = sorted([col for col in df.columns if col.startswith("MaxT-") and "*" not in col])
min_cols = sorted([col for col in df.columns if col.startswith("RainT-") and "*" not in col])

# Ensure lengths match
assert len(max_cols) == len(min_cols), "Mismatch in MaxT and Rainfall column count"

# Multiply corresponding MaxT and MinT columns and add to DataFrame
mult_cols = []
for max_col, min_col in zip(max_cols, min_cols):
    suffix = max_col.split("-")[1]
    new_col = f"MaxT-{suffix}*RainT-{suffix}"
    df[new_col] = df[max_col] * df[min_col]
    mult_cols.append(new_col)

# Step 2: Calculate Trend yield
m, b = np.polyfit(df['Year'], df['Yield'], 1)
df['Trend yield'] = df['Year'] * m + b

# Step 3: Calculate difference
df['difference'] = df['Yield'] - df['Trend yield']

# Step 4: Correlation of multiplied columns with 'difference'
corr_values = {col: df['difference'].corr(df[col]) for col in mult_cols}
corr_df = pd.DataFrame([corr_values])  # Single row

# Save correlation to file
corr_df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\with_forecast_corr_MaxT_Rainfall.xlsx", index=False)

# Step 5: Calculate Z30 and Z31
df['Z130'] = df[mult_cols].sum(axis=1)
df['Z131'] = df[mult_cols].multiply(corr_df.iloc[0], axis=1).sum(axis=1)

# Step 6: Save final DataFrame
df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\output_with_forecast_Z130_Z131.xlsx", index=False)

print("✅ All steps completed. Files saved successfully.")


###########----------------------------Multiply with Tmin and Rainfall -----------------###############
import pandas as pd
import numpy as np

# Load Excel file
df = pd.read_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\forecasted_trend_yield.xlsx")

# Step 1: Multiply MaxT-* and MinT-* columns
max_cols = sorted([col for col in df.columns if col.startswith("MinT-") and "*" not in col])
min_cols = sorted([col for col in df.columns if col.startswith("RainT-") and "*" not in col])

# Ensure lengths match
assert len(max_cols) == len(min_cols), "Mismatch in MinT and Rainfall column count"

# Multiply corresponding MaxT and MinT columns and add to DataFrame
mult_cols = []
for max_col, min_col in zip(max_cols, min_cols):
    suffix = max_col.split("-")[1]
    new_col = f"MinT-{suffix}*RainT-{suffix}"
    df[new_col] = df[max_col] * df[min_col]
    mult_cols.append(new_col)

# Step 2: Calculate Trend yield
m, b = np.polyfit(df['Year'], df['Yield'], 1)
df['Trend yield'] = df['Year'] * m + b

# Step 3: Calculate difference
df['difference'] = df['Yield'] - df['Trend yield']

# Step 4: Correlation of multiplied columns with 'difference'
corr_values = {col: df['difference'].corr(df[col]) for col in mult_cols}
corr_df = pd.DataFrame([corr_values])  # Single row

# Save correlation to file
corr_df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\with_forecast_corr_MinT_Rainfall.xlsx", index=False)

# Step 5: Calculate Z30 and Z31
df['Z230'] = df[mult_cols].sum(axis=1)
df['Z231'] = df[mult_cols].multiply(corr_df.iloc[0], axis=1).sum(axis=1)

# Step 6: Save final DataFrame
df.to_excel(r"D:\CIPL_WORK\Weather_Based_Yield_Jute\Practice in python\output_with_forecast_Z230_Z231.xlsx", index=False)

print("✅ All steps completed. Files saved successfully.")

