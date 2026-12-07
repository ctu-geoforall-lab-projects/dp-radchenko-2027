from grass.tools import Tools

tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window.
# r.neighbors fuses (averages) cell values over the neighborhood,
# producing a smoothed output raster of the same CELL data type.
tools.r_neighbors(
    input="elevation",
    output="bench_elevation_smoothed",
    size=5,
    method="average",
)
