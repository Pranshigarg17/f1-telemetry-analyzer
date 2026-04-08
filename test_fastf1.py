import matplotlib
matplotlib.use('TkAgg')

import fastf1
import matplotlib.pyplot as plt

fastf1.Cache.enable_cache('cache')

print("Loading session...")

session = fastf1.get_session(2023, 'Monza', 'Q')
session.load()

print("Session loaded!")

lap = session.laps.pick_driver('VER').pick_fastest()
telemetry = lap.get_telemetry()

print(telemetry.head())

plt.plot(telemetry['Distance'], telemetry['Speed'])
plt.title("Speed vs Distance")
plt.xlabel("Distance")
plt.ylabel("Speed")

plt.show()

input("Press Enter to exit...")