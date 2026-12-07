from grass.tools import Tools
import io

tools = Tools()

# Step 1: Calculate slope from elevation
# Format = degrees is default
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees"
)

# Step 2: Reclassify slopes greater than 15 degrees into steep areas (1)
# Since the slope raster is FCELL, use r.recode (r.reclass only supports integer/CELL)
# Rules:
# 0:15:0  -> Slopes 0 to 15 degrees are not steep
# 15:*:1  -> Slopes greater than 15 degrees are steep
rules = io.StringIO("0:15:0\n15:*:1\n")
tools.r_recode(
    input="bench_steep_slope",
    output="bench_steep_reclass",
    rules=rules
)

# Step 3: Convert steep areas raster to vector polygons
tools.r_to_vect(
    input="bench_steep_reclass",
    output="bench_steep",
    type="area"
)

# Optional: Clean up intermediate reclassified raster if not needed further (assuming standard practice, but not strictly required by task)
# tools.g_remove(pattern="bench_steep_reclass", flags="g")
