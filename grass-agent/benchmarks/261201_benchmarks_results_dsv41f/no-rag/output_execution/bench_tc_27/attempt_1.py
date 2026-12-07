from grass.tools import Tools

tools = Tools()

# Compute flow accumulation and drainage direction (D8) from the elevation raster
tools.r_watershed(
    elevation="elevation",
    drainage="drainage_dir",
    accumulation="flow_accumulation",
)

# Delineate the subwatershed draining to the outlet coordinate 640000,220000
tools.r_water_outlet(
    input="drainage_dir",
    output="bench_basin",
    coordinates="640000,220000",
)
