
import pandas as pd

# Read our cleaned CountryLens dataset
df = pd.read_csv("data/countries.csv")

print("COUNTRYLENS - EDA VIVA TEST")

# Question 1: Top 5 populated countries in Asia
print("\nTop 5 most populated countries in Asia:")

asia = df[df["region"] == "Asia"]

top5 = asia.nlargest(5, "population")

print(top5[["name", "population"]].to_string(index=False))

# Question 2: Population totals by region
print("\nTotal population by region:")

regional_population = (
    df.groupby("region")["population"]
    .sum()
    .sort_values(ascending=False)
)

print(regional_population)

# Question 3: Country counts per region
print("\nNumber of countries and territories by region:")

print(df.groupby("region").size())
