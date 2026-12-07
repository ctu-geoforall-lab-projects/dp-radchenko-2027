from grass.tools import Tools

import io

tools = Tools()

# Reclassify landuse on its native grid into a binary developed/undeveloped raster.
# landuse is CELL (integer, values 1-7):
#   1, 2      -> developed   -> 1
#   3 thru 7  -> undeveloped -> 0
rules = io.StringIO(
    "1 2 = 1 developed\n"
    "3 thru 7 = 0 undeveloped\n"
)

tools.r_reclass(
    input="landuse",
    output="distill_landuse_dev_binary",
    rules=rules,
    title="Landuse developed (1) versus undeveloped (0) binary",
    overwrite=True,
)
