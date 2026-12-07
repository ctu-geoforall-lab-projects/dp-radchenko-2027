from grass.tools import Tools

tools = Tools()

# Import boundary.shp into a new vector map in the active dataset.
# boundary.shp is a single polygon (area) feature; no attribute table.
tools.v_import(input="boundary.shp", output="bench_boundary")

# Create a 50 m buffer around the boundary polygons.
# v.buffer fuses overlapping buffers by default, so the result is a
# single merged buffered area with a single attribute row.
tools.v_buffer(
    input="bench_boundary",
    type="area",
    distance=50,
    output="bench_boundary_buffer",
)

# Calculate mean elevation for each buffered polygon using raster map
# values underneath (r.stats.zonal).
tools.r_stats_zonal(
    base="bench_boundary_buffer",
    cover="elevation",
    method="average",
    output="bench_boundary_buffer_stats",
)
