import pandas as pd


# JSON Files
data = {
    "CHN": {"COUNTRY": "China", "POP": 1398.72, "AREA": 9596.96, "GDP": 12234.78, "CONT": "Asia", "IND_DAY": None},
    "IND": {"COUNTRY": "India", "POP": 1351.16, "AREA": 3287.26, "GDP": 2575.67, "CONT": "Asia", "IND_DAY": "1947-08-15"},
    "USA": {"COUNTRY": "US", "POP": 329.74, "AREA": 9833.52, "GDP": 19485.39, "CONT": "N.America", "IND_DAY": "1776-07-04"},
    "GBR": {"COUNTRY": "UK", "POP": 66.44, "AREA": 242.50, "GDP": 2631.23, "CONT": "Europe", "IND_DAY": None},
}

df = pd.DataFrame(data=data).T

# Save as column-oriented JSON (default)
df.to_json("data-columns.json")

# Save as index-oriented JSON
df.to_json("data-index.json", orient="index")

# Read JSON back into a DataFrame
df_from_json = pd.read_json("data-columns.json")
print(df_from_json)


# Scaling in real-world data systems
# Ans: In real-world systems, JSON is used for APIs and data exchange, while
# large datasets use chunked reading, streaming, or faster formats like Parquet.


# Reflection & Discussion
# - Why is exception handling critical in production systems?
# Ans: It stops the program from crashing on missing files or bad data and
# lets it log or recover from errors safely.
#
# - Why should hard-coded file paths be avoided?
# Ans: Hard-coded paths break on other computers; relative paths or config
# variables work everywhere.
#
# - What problems can occur when importing external datasets?
# Ans: Missing values, wrong data types, encoding errors, or broken formatting.
#
# - How does automation improve reproducibility?
# Ans: Running the same script on the same data gives the exact same result
# every time without manual mistakes.
