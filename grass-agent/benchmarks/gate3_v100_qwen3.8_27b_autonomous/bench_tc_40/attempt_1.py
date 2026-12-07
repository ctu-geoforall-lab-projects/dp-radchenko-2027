from grass.tools import Tools
tools = Tools()

# Step 1: Identify connected components (clumps) of the lakes raster
tools.r_clump(
    input="lakes",
    output="bench_lake_clumps",
    title="Connected lake components"
)

# Step 2: Convert the clump raster to vector polygons
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
    flags="-s"
)
