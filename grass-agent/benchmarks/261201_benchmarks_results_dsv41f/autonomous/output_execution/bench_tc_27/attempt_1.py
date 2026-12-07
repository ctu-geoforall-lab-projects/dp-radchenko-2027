from grass.tools import Tools
tools = Tools()

# Drainage direction (flow) and watershed basins from the elevation DEM.
# Available dataset raster used: elevation (cells 10 m, extent covers outlet 640000,220000)
tools.r_watershed(
    elevation="elevation",
    drainage="bench_drainage",
    basin="bench_basins",
    threshold=1000,
)

# Delineate the subwatershed upstream of the outlet point
tools.r_water_outlet(
    input="bench_drainage",
    output="bench_basin",
    coordinates="640000,220000",
)
