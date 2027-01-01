
from pydantic import ValidationError
from validate_data import Country

print("\nPYDANTIC VALIDATION TEST")

# Create a deliberately invalid country
test_record = {
    "name": "Testland",
    "capital": "Test City",
    "region": "Asia",
    "subregion": "Southern Asia",
    "population": -500,
    "area_km2": 1000,
    "population_density": 0
}

try:
    country = Country.model_validate(test_record)
    print("Record accepted:", country.name)

except ValidationError as error:
    print("Invalid record rejected!")
    print(error)

# TEST 2: Reject a country with negative area

print("\nTesting invalid geographical area")

area_test = test_record.copy()

# Give the country a valid population
area_test["population"] = 100000

# Deliberately enter an invalid area
area_test["area_km2"] = -100

try:
    Country.model_validate(area_test)
    print("Record accepted")

except ValidationError as error:
    print("Invalid area rejected!")
    print(error)
