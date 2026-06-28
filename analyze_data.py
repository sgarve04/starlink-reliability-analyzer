import pandas as pd
import glob
import matplotlib.pyplot as plt
import json

# Load Configuration
with open('config.json', 'r') as f:
    config = json.load(f)

# Ingest Data
file_list = glob.glob(config['data_source'])
master_df = pd.concat([pd.read_csv(f) for f in file_list], ignore_index=True)

# Metric Functions
def plot_fpy():
    results = master_df.groupby('batch_id')['result'].value_counts(normalize=True).unstack()
    (results['PASS'] * 100).plot(kind='bar', color='skyblue')
    plt.title('FPY')
    plt.savefig('FPY_Report.png')
    plt.close()

def plot_voltage():
    master_df['voltage'].hist(bins=20, color='salmon')
    plt.title('Voltage Distribution')
    plt.savefig('Voltage_Report.png')
    plt.close()

def plot_throughput():
    master_df['start_time'] = pd.to_datetime(master_df['start_time'])
    master_df.set_index('start_time').resample('h').size().plot(kind='line')
    plt.title('Throughput')
    plt.savefig('Throughput_Report.png')
    plt.close()

def plot_temp():
    plt.scatter(master_df['temperature'], master_df['voltage'])
    plt.title('Temperature Drift')
    plt.savefig('Temp_Report.png')
    plt.close()

def plot_defect():
    total = len(master_df)
    fails = len(master_df[master_df['result'] == 'FAIL'])
    plt.bar(['Fails'], [(fails/total)*100], color='red')
    plt.title('Defect Rate %')
    plt.savefig('Defect_Report.png')
    plt.close()

METRIC_REGISTRY = {
    "FPY": plot_fpy,
    "Voltage_Dist": plot_voltage,
    "Throughput": plot_throughput,
    "Temperature_Drift": plot_temp,
    "Defect_Rate": plot_defect
}

# Execution Engine with Error Handling
for metric in config['metrics']:
    if metric in METRIC_REGISTRY:
        print(f"Running: {metric}")
        try:
            METRIC_REGISTRY[metric]()
        except Exception as e:
            print(f"  -> ERROR generating {metric}: {e}")
    else:
        print(f"CRITICAL: {metric} not found in Registry!")
