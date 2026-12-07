from grass.tools import Tools

tools = Tools()

# Connected component clumping of the lakes raster, producing a CELL clump map.
# r.clump fuses adjacent cells with identical non-NULL values into connected
# components. The -d flag activates diagonal clump tracing (optional).
tools.r_clump(
    input="lakes",
    output="bench_lake_clumps",
)

# Convert the lake clump raster to vector area polygons.
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
)
