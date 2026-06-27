import os
import fastf1
import matplotlib.pyplot as plt

# Garante que a pasta "cache" exista antes de ativar o cache do FastF1
cache_dir = "cache"
if not os.path.exists(cache_dir):
    os.makedirs(cache_dir)

fastf1.Cache.enable_cache(cache_dir)

session = fastf1.get_session(
    2024,
    "Monaco",
    "Q")
session.load()
lap = session.laps.pick_fastest()
pos = lap.get_pos_data()
plt.figure(figsize=(8,8))
plt.plot(
    pos["X"],
    pos["Y"],
    lw=4)
plt.axis("equal"),plt.title("Monaco GP Track")
plt.show()