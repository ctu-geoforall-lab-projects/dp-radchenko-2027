from grass.tools import Tools
tools = Tools()

# Import the boundary shapefile into the current GRASS project/mapset.
# v.import automatically reprojects the input to match the current region,
# so the boundary shapefile is aligned with the elevation raster below.
tools.v_import(input="boundary.shp", output="bench_boundary")

# Create a 50 m buffer around each boundary polygon. r.buffer fuses (combines)
# overlapping buffers by default, so no special handling of overlaps is needed.
tools.r_buffer(
    input="bench_boundary",
    output="bench_boundary_buffer",
    distances=50,
    units="meters",
)

# Calculate mean elevation per buffered polygon using raster stats on the
# fused buffer map. v.rast.stats averages the raster values (CELL) within each
# vector category/zone, producing a mean elevation value for each buffer.
tools.v_rast_stats(
    map="bench_boundary_buffer",
    raster="elevation",
    column_prefix="elev",
    method="average",
)
