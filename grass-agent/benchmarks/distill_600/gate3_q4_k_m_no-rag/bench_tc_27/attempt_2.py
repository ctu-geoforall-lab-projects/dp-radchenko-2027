from grass.tools import Tools

tools = Tools()

# Drainage direction (flow direction) from all cells to the given outlet.
# DCELL (floating-point) output required by r.watershed -b.
tools.r_slope_aspect(
    elevation="elevation",
    drainage="bench_direction",
    format="DCELL",
)

# Subwatershed basin draining to the specified outlet coordinate.
tools.r_watershed(
    input="bench_direction",
    output="bench_basin",
    basin="bench_basin",
    flags="b",
    coordinates="640000,220000",
)
