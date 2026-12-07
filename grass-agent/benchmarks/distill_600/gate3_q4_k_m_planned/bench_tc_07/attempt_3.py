from grass.tools import Tools
tools = Tools()

# Import the boundary shapefile into the current GRASS project/mapset.
# v.import automatically reprojects the input to match the current region,
# so the boundary shapefile is aligned with the elevation raster below.
tools.v_import(input="boundary.shp", output="bench_boundary")

# Create a 50 m buffer around each boundary polygon. r.buffer fuses
# (combines) overlapping buffers by default, so no special flags are needed.
tools.r_buffer(
    input="bench_boundary",
    output="bench_boundary_buffer",
    distances=50,
    units="meters",
)

# Calculate mean elevation for each buffered polygon using raster stats.
# v.rast.stats uploads the mean (average) value to a new attribute column
# "elev_mean" in the boundary buffer attribute table.
tools.v_rast_stats(
    map="bench_boundary_buffer",
    raster="elevation",
    method="average",
    column_prefix="elev",
)
