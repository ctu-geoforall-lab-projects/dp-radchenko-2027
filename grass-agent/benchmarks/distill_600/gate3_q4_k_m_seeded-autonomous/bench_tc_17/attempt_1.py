from grass.tools import Tools

tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window.
# r.neighbors method="average" performs a simple cell-wise average over
# the neighborhood of each cell. The -n flag propagates non-NULL values
# into areas outside the input map's extent, so that the full extent of
# the elevation raster is preserved in the smoothed output.
tools.r_neighbors(
    input="elevation",
    output="bench_elevation_smoothed",
    method="average",
    size=5,
    flags="n",
)
