from grass.tools import Tools
tools = Tools()

# Compute drainage direction from elevation
drainage = "bench_drainage"
tools.r_watershed(
    elevation="elevation",
    drainage=drainage,
    flags="s"
)

# Delineate the subwatershed basin draining to outlet coordinate 640000,220000
tools.r_water_outlet(
    input=drainage,
    output="bench_basin",
    coordinates="640000,220000"
)
