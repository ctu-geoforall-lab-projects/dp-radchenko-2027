from grass.tools import Tools

tools = Tools()

# Inspect the lakes raster (CELL) before reclassifying/clumping it.
lake_info = tools.describe_raster(map_name="lakes")
print(lake_info)

# Connected component clumping of the lakes raster, producing a CELL clump map.
# r.clump fuses adjacent cells with identical non-NULL values into connected
# components. The -z flag writes the clump ID directly to the input raster,
# overwriting the existing (FCELL) storage without creating a new output map.
tools.r_clump(
    input="lakes",
    output="bench_lake_clumps",
    flags="z",
)

# Convert the lake clump raster to vector area polygons.
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
)
