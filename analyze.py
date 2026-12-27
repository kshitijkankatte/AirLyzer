import os

import matplotlib.pyplot as plt
import pandas as pd

# loading dataframes
df = pd.read_csv("data/parsed/baro.csv")
g_df = pd.read_csv("data/parsed/gps.csv")
b_df = pd.read_csv("data/parsed/bat.csv")


time_min = df["TimeUS"].min()
time_max = df["TimeUS"].max()

elapsed_time = (time_max - time_min) / 1000000

# altitude using barometer
max_altitude = df["Alt"].max()
m_a = g_df["Alt"].max()

print(f"Flight time: {elapsed_time / 60:.2f} minutes")
print(f"Maximum altitude reached based on barometer: {max_altitude:.2f} meters")
print(f"Maximum altitude reached based on gps: {m_a:.2f} meters")

# plotting
b_df["TimeSec"] = (b_df["TimeUS"] - b_df["TimeUS"].iloc[0]) / 1000000

plt.plot(b_df["TimeSec"], b_df["VoltR"])
plt.xlabel("Time (seconds)")
plt.ylabel("Battery Voltage (V)")
plt.title("Battery Voltage vs Time")

os.makedirs("plots", exist_ok=True)
plt.savefig("plots/battery_voltage.png", dpi=150, bbox_inches="tight")

plt.show()
