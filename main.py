import random
import pandas as pd
from datetime import datetime
import os

aqi = random.randint(20, 300)
temperature = random.randint(20, 40)
humidity = random.randint(30, 90)

if aqi <= 50:
    status = "Good"
elif aqi <= 100:
    status = "Moderate"
elif aqi <= 200:
    status = "Poor"
else:
    status = "Hazardous"

alert = "YES" if aqi > 150 else "NO"

data = {
    "Timestamp": [datetime.now()],
    "AQI": [aqi],
    "Temperature": [temperature],
    "Humidity": [humidity],
    "Status": [status],
    "Alert": [alert]
}

df = pd.DataFrame(data)

csv_file = "data/air_quality_log.csv"

if not os.path.exists(csv_file):
    df.to_csv(csv_file, index=False)
else:
    df.to_csv(csv_file, mode="a", header=False, index=False)

print("Data Saved Successfully")