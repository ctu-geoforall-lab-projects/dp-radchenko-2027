from grass.tools import Tools
import io

tools = Tools()

# Reclassify landuse into two tiers:
#   categories 1 and 2      -> 1
#   categories 3 through 5  -> 2
#   all other categories    -> NULL
rules = io.StringIO(
    "1 2 = 1 first tier\n"
    "3 thru 5 = 2 second tier\n"
    "* = NULL\n"
)

tools.r_reclass(
    input="landuse",
    output="distill_landuse_two_tiers",
    rules=rules,
    title="Landuse distilled into two tiers",
    overwrite=True,
)

# Convert the raster tiers into vector area polygons,
# keeping the raster category values (1 and 2) as vector categories.
tools.r_to_vect(
    input="distill_landuse_two_tiers",
    output="distill_landuse_tier_polys",
    type="area",
    column="value",
    flags="sv",
    overwrite=True,
)
