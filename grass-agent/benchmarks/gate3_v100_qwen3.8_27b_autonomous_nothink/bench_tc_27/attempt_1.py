from grass.tools import Tools
tools = Tools()

# Compute drainage direction and basin raster from elevation
drainage = "bench_drainage"
tools.r_watershed(
    elevation="elevation",
    drainage=drainage,
    basin="bench_basin_all",
    flags="-s"
)

# Delineate the subwatershed basin draining to outlet coordinate 640000,220000
tools.r_water_outlet(
    input=drainage,
    output="bench_basin",
    coordinates="640000,220000"
)
