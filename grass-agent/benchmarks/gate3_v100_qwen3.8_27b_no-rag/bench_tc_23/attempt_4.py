from grass.tools import Tools
tools = Tools()

tools.r_watershed(
    elevation="elevation",
    accumulation="accumulation",
    drainage="drainage",
    basin="basin",
    stream="stream",
    length_slope="length_slope",
    slope_steepness="slope_steepness",
    threshold=100
)
