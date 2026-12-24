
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
