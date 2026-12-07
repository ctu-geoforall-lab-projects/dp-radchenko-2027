from grass.tools import Tools
tools = Tools()

# Identify connected components (clumps) in the lakes raster
tools.r_clump(
    input="lakes",
    output="bench_lake_clumps",
    title="Connected lake components"
)

# Convert clump raster to vector area polygons (smooth corners for better appearance)
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
    flags="-s"
)
