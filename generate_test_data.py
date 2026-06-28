import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Create dummy data
num_records = 100
data = {
    'batch_id': [random.choice(['Batch_A', 'Batch_B']) for _ in range(num_records)],
    'result': [random.choice(['PASS', 'FAIL']) for _ in range(num_records)],
    'voltage': np.random.normal(12.0, 0.5, num_records),
    'temperature': np.random.normal(22.0, 2.0, num_records),
    'start_time': [datetime.now() - timedelta(minutes=random.randint(1, 60)) for _ in range(num_records)]
}

df = pd.DataFrame(data)
df['end_time'] = df['start_time'] + pd.to_timedelta(np.random.randint(30, 90, num_records), unit='s')

# Save to the subfolder
df.to_csv('starlink_data/test_data.csv', index=False)
print("Successfully generated starlink_data/test_data.csv")
