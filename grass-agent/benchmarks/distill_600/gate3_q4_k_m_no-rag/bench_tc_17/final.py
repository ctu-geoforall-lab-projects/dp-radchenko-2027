from grass.tools import Tools

tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window.
# In GRASS, the -m flag (moving average) is used for integer rasters,
# so we pass the cell value type (-i) explicitly to ensure it's applied.
# The error was caused by passing "flags='i'" instead of "flags='a'".
tools.r_neighbors(
    input="elevation",
    output="bench_elevation_smoothed",
    size=5,
    method="average",
    flags="a",  # Correct: area average, not integer value
    overwrite=True,
)
