import pandas as pd
import requests

# 1. Insert your personal NASA API key here
api_key = 'FcWDnG6cLNJBQdKPwTQgDDnbngLbhBhLBPTW6TJ7'
start_date = '2026-05-01'  # Choose your desired start date (YYYY-MM-DD)
end_date = '2026-05-07'    # Up to 7 days later for the /feed endpoint

# Construct the API request URL based on NASA NeoWs documentation
url = f'https://api.nasa.gov/neo/rest/v1/feed?start_date={start_date}&end_date={end_date}&api_key={api_key}'

# 2. Make the API request
response = requests.get(url)
data = response.json()

# 3. Parse and extract all 6 key variables
rows = []
for date, asteroids in data.get('near_earth_objects', {}).items():
    for ast in asteroids:
        ast_id = ast.get('id')
        is_hazardous = ast.get('is_potentially_hazardous_asteroid')
        abs_magnitude = ast.get('absolute_magnitude_h')

        # Extract max estimated diameter in kilometers
        diameter_max = (
            ast.get('estimated_diameter', {})
            .get('kilometers', {})
            .get('estimated_diameter_max')
        )

        # Extract close approach data (velocity and miss distance)
        close_approach_data = ast.get('close_approach_data', [])
        rel_velocity = None
        miss_distance = None
        
        if close_approach_data:
            rel_velocity = (
                close_approach_data[0]
                .get('relative_velocity', {})
                .get('kilometers_per_second')
            )
            miss_distance = (
                close_approach_data[0]
                .get('miss_distance', {})
                .get('kilometers')
            )

        rows.append({
            'Asteroid_ID': ast_id,
            'Estimated_Diameter_Max': diameter_max,
            'Relative_Velocity': rel_velocity,
            'Miss_Distance_KM': miss_distance,
            'Absolute_Magnitude_H': abs_magnitude,
            'Is_Potentially_Hazardous': is_hazardous,
        })

# 4. Convert into a Pandas DataFrame
df = pd.DataFrame(rows)

# Display the first few rows in your console to verify all 6 columns
print(df.head())

# 5. Automatically save the full dataset to a CSV file for your capstone workflow
df.to_csv('neo_full_clean_data.csv', index=False)
print("\nSuccess! Full 6-variable dataset saved to 'neo_full_clean_data.csv'.")
