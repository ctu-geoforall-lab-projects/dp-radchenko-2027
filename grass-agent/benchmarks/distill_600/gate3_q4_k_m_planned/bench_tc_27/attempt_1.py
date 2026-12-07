from grass.tools import Tools

tools = Tools()

# Drainage direction map from the elevation surface (cost surface)
tools.r_drain(
    input="elevation",
    output="bench_drain_dir",
    start_coordinates="640000,220000",
)

# Watershed basin delineated from the drainage direction to the given outlet
tools.r_water_outlet(
    input="bench_drain_dir",
    output="bench_basin",
    coordinates="640000,220000",
)
