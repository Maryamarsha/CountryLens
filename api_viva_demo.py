
import requests

# CountryLens - API Viva Demonstration

url = "https://countries.dev/countries"

print("COUNTRYLENS API TEST")
print("--------------------")

try:
    # Send request to the API
    response = requests.get(url, timeout=30)

    print("Request method:", response.request.method)
    print("API endpoint:", response.url)
    print("Query parameters: None")
    print("HTTP status code:", response.status_code)

    # Check if the request failed
    response.raise_for_status()

    # Convert JSON to Python data
    countries = response.json()

    # Check if a valid list was returned
    if not isinstance(countries, list) or not countries:
        raise ValueError("Invalid country data returned")

    print("\nAPI request successful!")
    print("Total records received:", len(countries))
# Verify required API fields
for country in countries:
    if not isinstance(country, dict):
        raise ValueError("Invalid country record")

    if "name" not in country or "population" not in country:
        raise ValueError("Required fields missing")

print("API data structure verified!")
    print("\nFirst 3 countries:")
    for country in countries[:3]:
        print(country.get("name"),
              "-", country.get("population"))

except requests.exceptions.HTTPError as error:
    status = error.response.status_code

    if status == 429:
        print("Error: Too many requests (429)")
    elif status >= 500:
        print("Error: API server problem")
    else:
        print("HTTP error:", status)

except requests.exceptions.Timeout:
    print("Error: API request timed out")

except requests.exceptions.RequestException as error:
    print("Network error:", error)

except ValueError as error:
    print("Data error:", error)
