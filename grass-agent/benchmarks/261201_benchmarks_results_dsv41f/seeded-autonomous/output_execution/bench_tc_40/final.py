from grass.tools import Tools
tools = Tools()

# Identify connected components (clumps) in the lakes raster
tools.r_clump(input="lakes", output="bench_lake_clumps")

# Convert the clump raster to vector polygons
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
    column="value",
)
