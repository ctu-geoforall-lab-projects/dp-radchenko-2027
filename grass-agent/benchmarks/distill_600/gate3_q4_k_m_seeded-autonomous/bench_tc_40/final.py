from grass.tools import Tools

tools = Tools()

# Clump connected components of the lakes raster (-d traces diagonals)
tools.r_clump(
    input="lakes",
    output="bench_lake_clumps",
    title="Connected lake clumps",
    flags="d",
)

# Convert clumped raster polygons to vector area features
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
)
