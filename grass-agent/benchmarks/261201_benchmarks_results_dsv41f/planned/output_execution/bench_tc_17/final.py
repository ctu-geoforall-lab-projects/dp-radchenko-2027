from grass.tools import Tools
tools = Tools()

# The planned r.smooth.edgepreserve cannot perform a 5x5 moving average window
# (it has no window-size parameter). The correct GRASS tool for a moving average
# of a given window size is r.neighbors (also referenced in the r.smooth.edgepreserve
# documentation example). Using size=5 with method=average.
tools.r_neighbors(
    input="elevation",
    output="bench_elevation_smoothed",
    method="average",
    size=5,
)
