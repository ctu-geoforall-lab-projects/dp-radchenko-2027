from grass.tools import Tools
import io

tools = Tools()

# Slope in degrees from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees",
    precision="FCELL",
)

# Reclassify: slopes greater than 15 degrees become category 1 (steep), everything else NULL
rules = io.StringIO("15:*:1\n")
tools.r_recode(
    input="bench_steep_slope",
    output="bench_steep_reclass",
    rules=rules,
    title="Steep areas (slope > 15 degrees)",
)

# Convert steep areas to vector polygons
tools.r_to_vect(
    input="bench_steep_reclass",
    output="bench_steep",
    type="area",
    column="value",
    flags="s",
)
