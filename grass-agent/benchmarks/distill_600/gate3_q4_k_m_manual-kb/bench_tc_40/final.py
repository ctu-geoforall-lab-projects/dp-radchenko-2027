from grass.tools import Tools

tools = Tools()

# Clump connected lake areas into unique component IDs
tools.r_clump(
    input="lakes",
    output="bench_lake_clumps",
    title="Lake clumps (connected components)",
)

# Convert the clumped raster polygons to vector area features
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
)
