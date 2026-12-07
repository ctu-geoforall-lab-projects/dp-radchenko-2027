from grass.tools import Tools

tools = Tools()

# lakes is a vector map (points), so use v.extract to create a raster mask.
# "type=point" ensures only lake points are extracted, producing a raster with
# 1 (TRUE) on lake cells and NULL elsewhere. The -b flag forces the output to be
# a binary raster (0/1).
tools.v_extract(
    input="lakes",
    type="point",
    output="bench_lakes_mask",
    overwrite=True,
)
