from grass.tools import Tools

tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window.
# r.neighbors is available in GRASS 8.5 and provides various neighborhood
# statistics including "average" (moving mean/average).
tools.r_neighbors(
    input="elevation",
    output="bench_elevation_smoothed",
    size=5,
    method="average",
)
