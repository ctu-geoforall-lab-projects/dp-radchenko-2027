from grass.tools import Tools
tools = Tools()

# Clump the lakes raster
clump_raster = tools.r_clump(
    input="lakes",
    output="bench_lake_clumps",
    title="Bench Lake Clumps",
    threshold=0.01,
    minsize=1,
    flags="d"
)

# Convert the clumped raster to vector polygons
tools.r_to_vect(
    input=clump_raster,
    output="bench_lake_clump_polygons",
    type="area",
    column="value",
    flags="s"
)
