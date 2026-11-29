import pandas as pd
import requests
import datetime

# 1. Insert your personal NASA API key here
api_key = "FcWDnG6cLNJBQdKPwTQgDDnbngLbhBhLBPTW6TJ7"
start_date = "2026-05-01"  # Start of the month
end_date = "2026-05-31"  # End of the month

start_dt = datetime.datetime.strptime(start_date, "%Y-%m-%d")
end_dt = datetime.datetime.strptime(end_date, "%Y-%m-%d")

all_rows = []

current_start = start_dt
while current_start <= end_dt:
    current_end = min(current_start + datetime.timedelta(days=6), end_dt)

    s_str = current_start.strftime("%Y-%m-%d")
    e_str = current_end.strftime("%Y-%m-%d")

    url = f"https://api.nasa.gov/neo/rest/v1/feed?start_date={s_str}&end_date={e_str}&api_key={api_key}"

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        for date, asteroids in data.get("near_earth_objects", {}).items():
            for ast in asteroids:
                ast_id = ast.get("id")
                is_hazardous = ast.get("is_potentially_hazardous_asteroid")
                abs_magnitude = ast.get("absolute_magnitude_h")

                diameter_max = (
                    ast.get("estimated_diameter", {})
                    .get("kilometers", {})
                    .get("estimated_diameter_max")
                )

                close_approach_data = ast.get("close_approach_data", [])
                rel_velocity = None
                miss_distance = None

                if close_approach_data:
                    rel_velocity = (
                        close_approach_data[0]
                        .get("relative_velocity", {})
                        .get("kilometers_per_second")
                    )
                    miss_distance = (
                        close_approach_data[0].get("miss_distance", {}).get("kilometers")
                    )

                all_rows.append({
                    "Asteroid_ID": ast_id,
                    "Estimated_Diameter_Max": diameter_max,
                    "Relative_Velocity": rel_velocity,
                    "Miss_Distance_KM": miss_distance,
                    "Absolute_Magnitude_H": abs_magnitude,
                    "Is_Potentially_Hazardous": is_hazardous,
                })
    else:
        print(f"Error fetching data for {s_str} to {e_str}: {response.status_code}")

    current_start = current_end + datetime.timedelta(days=1)

# 4. Convert into a Pandas DataFrame
df = pd.DataFrame(all_rows)

# Display summary info
print(f"Total rows fetched for the month: {len(df)}")
print(df.head())

# 5. Save the expanded dataset to CSV
df.to_csv("neo_month_clean_data.csv", index=False)
print(
    "\nSuccess! Full month dataset saved to 'neo_month_clean_data.csv' with"
    f" {len(df)} total records."
)
