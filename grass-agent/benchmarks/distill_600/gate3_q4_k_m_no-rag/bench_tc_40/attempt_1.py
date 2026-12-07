from grass.tools import Tools

tools = Tools()

# Connected components of the lakes raster (CELL map, values = 1)
tools.r_clump(
    input="lakes",
    output="bench_lake_clumps",
)

# Convert the clumped raster to vector area polygons
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
)
