from iskToPlex import plexPerLoss
from plexToUsdConv import usdtoplexconversion


usdPerPlex = usdtoplexconversion()
print(f"One plex costs ${usdPerPlex} USD")

#plexPerLoss()
plexLost = plexPerLoss()
# print(f"plex costs {iskPerPlex} isk")
# print(f"your loss was {iskPerLoss} isk")
print(f"you lost {plexLost} plex")

usdPerLoss = plexLost*usdPerPlex

print(f"you lost ${usdPerLoss}")
