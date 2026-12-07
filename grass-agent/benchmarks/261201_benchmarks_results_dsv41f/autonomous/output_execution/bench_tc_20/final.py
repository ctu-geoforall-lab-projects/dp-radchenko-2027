from grass.tools import Tools
import io

tools = Tools()

# The landuse raster (landuse@PERMANENT) is CELL with integer values 1..7.
# Broad categories:
#   1        -> 1 Developed
#   2, 3     -> 2 Agriculture / herbaceous
#   4        -> 3 Forest
#   5        -> 4 Water
#   6        -> 5 Wetland
#   7        -> 6 Barren / sediment

rules = io.StringIO(
    "1 = 1 Developed\n"
    "2 3 = 2 Agriculture and herbaceous\n"
    "4 = 3 Forest\n"
    "5 = 4 Water\n"
    "6 = 5 Wetland\n"
    "7 = 6 Barren and sediment\n"
    "* = NULL\n"
    "end\n"
)

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=rules,
    title="Landuse reclassified into broad categories",
    overwrite=True,
)
