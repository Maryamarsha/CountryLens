
import requests
import pandas as pd
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# STEP 1: Extract data from API
url = "https://countries.dev/countries"

# Retry temporary API failures
retry_policy = Retry(
    total=2,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"],
    raise_on_status=False
)

session = requests.Session()
session.mount(
    "https://",
    HTTPAdapter(max_retries=retry_policy)
)

try:
    response = session.get(url, timeout=30)

    print("API status:", response.status_code)

    response.raise_for_status()

    countries = response.json()

    if not isinstance(countries, list) or not countries:
        raise ValueError("Invalid country data received")

    print("Data fetched successfully!")
    print("API records:", len(countries))

except (requests.exceptions.RequestException, ValueError) as error:
    print("API extraction failed:", error)
    raise SystemExit(1)

finally:
    session.close()


# STEP 2: Convert JSON into a Pandas DataFrame
df = pd.DataFrame(countries)
original_count = len(df)

# STEP 3: Select the columns we need
columns = [
    "name", "capital", "region",
    "subregion", "population", "area"
]

df = df[columns].copy()

# STEP 4: Remove duplicate countries
before_duplicates = len(df)

df = df.drop_duplicates(subset=["name"])

duplicates_removed = before_duplicates - len(df)

# STEP 5: Handle missing text values
for column in ["capital", "region", "subregion"]:
    df[column] = df[column].fillna("Unknown")
    df[column] = df[column].replace("", "Unknown")

# STEP 6: Convert numbers to numeric values
df["population"] = pd.to_numeric(
    df["population"], errors="coerce"
)
df["area"] = pd.to_numeric(
    df["area"], errors="coerce"
)

# Remove records with missing names or populations
before_missing = len(df)

df = df.dropna(subset=["name", "population"])

missing_removed = before_missing - len(df)

# Invalid or zero area cannot be used for density
df.loc[df["area"] <= 0, "area"] = float("nan")

# STEP 7: Calculate population density
df["population_density"] = (
    df["population"] / df["area"]
).round(2)

# Rename area column
df = df.rename(columns={"area": "area_km2"})

# STEP 8: Display cleaned data
print("\nTotal cleaned records:", len(df))
print("\n--- DATA CLEANING REPORT ---")
print("Original records:", original_count)
print("Duplicates removed:", duplicates_removed)
print("Missing required values removed:", missing_removed)
print("Final cleaned records:", len(df))
print("Missing population densities:",
      df["population_density"].isna().sum())
print("\nFirst 5 countries:")
print(df.head().to_string(index=False))

print("\nMissing density values:",
      df["population_density"].isna().sum())
