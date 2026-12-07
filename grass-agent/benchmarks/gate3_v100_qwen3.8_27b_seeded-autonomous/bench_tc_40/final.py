from grass.tools import Tools
tools = Tools()

# Step 1: Identify connected components (clumps) of the lakes raster
# Lakes is a CELL (integer) raster, so r.clump works directly on category values.
# Default 4-neighbor connectivity is used (no -d flag).
tools.r_clump(
    input="lakes",
    output="bench_lake_clumps"
)

# Step 2: Convert the clump raster to vector polygons (area features)
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area"
)
