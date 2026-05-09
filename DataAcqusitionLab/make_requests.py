import urllib.request
import json
import time


API_TOKEN = "rlmzkdRrJiYIKqrGRBLflrncolGAmijx"

# Base URL
BASE_URL = "https://www.ncdc.noaa.gov/cdo-web/api/v2/locations"

# Parameters
LIMIT = 1000   # max allowed per request
TOTAL_RECORDS = 38859  # from metadata
NUM_REQUESTS = (TOTAL_RECORDS // LIMIT) + 1  # should be 39

# Loop through all pages
for i in range(NUM_REQUESTS):
    offset = i * LIMIT + 1  # NOAA offset starts at 1

    url = f"{BASE_URL}?limit={LIMIT}&offset={offset}"

    print(f"Request {i}: Fetching offset {offset}")

    # Create request with headers
    request = urllib.request.Request(url)
    request.add_header("token", API_TOKEN)

    try:
        with urllib.request.urlopen(request) as response:
            data = response.read().decode("utf-8")
            json_data = json.loads(data)

            # Save to file
            filename = f"locations_{i}.json"
            with open(filename, "w") as f:
                json.dump(json_data, f, indent=4)

            print(f"Saved {filename}")

        # Avoid hitting rate limits
        time.sleep(1)

    except Exception as e:
        print(f"Error on request {i}: {e}")
        break