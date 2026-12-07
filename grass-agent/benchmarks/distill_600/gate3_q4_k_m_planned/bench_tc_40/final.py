from grass.tools import Tools
tools = Tools()

# Identify connected components (clumps) of the lakes raster.
# r.clump fuses adjacent cells with identical categories by default,
# so the resulting clumps are contiguous areas of water bodies.
tools.r_clump(input="lakes", output="bench_lake_clumps")

# Convert the clump raster to vector area polygons.
# -s smooths corners of the area features for a nicer appearance.
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
    flags="s",
)
