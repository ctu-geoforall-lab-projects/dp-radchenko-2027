from grass.tools import Tools
tools = Tools()

# Step 1: Identify connected components of the lakes raster
clump_raster = tools.r_clump(
    input="lakes",
    output="bench_lake_clumps"
)

# Step 2: Convert the clump raster to vector polygons
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
    column="value"
)
