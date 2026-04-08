import fastf1
from fastf1 import plotting
import matplotlib.pyplot as plt
import os

# --- SETUP ---
cache_dir = 'f1_cache'
if not os.path.exists(cache_dir): os.makedirs(cache_dir)
fastf1.Cache.enable_cache(cache_dir)
plotting.setup_mpl(misc_mpl_mods=False)

# --- LOAD DATA ---
session = fastf1.get_session(2024, 'Austria', 'Q')
session.load()

# Get laps
ver_lap = session.laps.pick_driver('VER').pick_fastest()
nor_lap = session.laps.pick_driver('NOR').pick_fastest()

# Get telemetry
ver_tel = ver_lap.get_telemetry().add_distance()
nor_tel = nor_lap.get_telemetry().add_distance()

# Calculate the Delta (Time difference)
# This compares Norris to Verstappen (Reference)
delta_time, ref_tel, target_tel = fastf1.utils.delta_time(ver_lap, nor_lap)

# --- CREATE DASHBOARD (3 Rows) ---
fig, ax = plt.subplots(3, 1, figsize=(12, 10), gridspec_kw={'height_ratios': [3, 1, 1]})

# 1. SPEED
ax[0].plot(ver_tel['Distance'], ver_tel['Speed'], color='blue', label='Verstappen')
ax[0].plot(nor_tel['Distance'], nor_tel['Speed'], color='orange', label='Norris')
ax[0].set_ylabel('Speed (km/h)')
ax[0].legend(loc='lower right')
ax[0].set_title(f"Detailed Analysis: {session.event['EventName']} 2024")

# 2. THROTTLE
ax[1].plot(ver_tel['Distance'], ver_tel['Throttle'], color='blue')
ax[1].plot(nor_tel['Distance'], nor_tel['Throttle'], color='orange')
ax[1].set_ylabel('Throttle %')

# 3. TIME DELTA (The New Part!)
# Negative means Norris is faster, positive means Verstappen is faster
ax[2].plot(ref_tel['Distance'], delta_time, color='white')
ax[2].axhline(0, color='grey', linestyle='--') # The "Zero" line
ax[2].set_ylabel('Delta (s)')
ax[2].set_xlabel('Distance (m)')

plt.tight_layout()
plt.show()