from grass.tools import Tools

tools = Tools()

# Inspect the lakes raster (CELL integer) before reclassifying/clumping.
# r.clump fuses adjacent cells with identical values into connected components,
# so the lakes raster is already a component map (values are lake IDs).
# No reclassification or thresholding is needed; the raster is ready to clump.
tools.r_clump(
    input="lakes",
    output="bench_lake_clumps",
)

# Convert the fused lake clumps into vector area polygons.
# r.to.vect type=area fuses adjacent clumps into single merged polygons,
# so the -s flag (smooth corners) is used to create nicer, smoothed geometries.
tools.r_to_vect(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygons",
    type="area",
    flags="s",
)
