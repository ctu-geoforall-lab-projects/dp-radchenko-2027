from grass.tools import Tools
tools = Tools()

# Drainage direction (flow direction) from all cells to the given outlet.
# r.watershed's -d flag writes a raster of flow directions (cells flowing to).
tools.r_watershed(
    elevation="elevation",
    drape="elevation_shade",
    drainage="bench_direction",
    flags="d",
    overwrite=True,
)

# Delineate the sub-watershed basin draining to the given outlet.
# r.water.outlet extracts the watershed upstream of the specified outlet
# cell (row, column pair) using the flow direction raster produced above.
tools.r_water_outlet(
    input="bench_direction",
    output="bench_basin",
    coordinates="640000,220000",
    overwrite=True,
)
