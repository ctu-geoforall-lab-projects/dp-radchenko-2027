from grass.tools import Tools

tools = Tools()

import io
import grass.script

# Reclassify the native landuse grid into a binary developed/undeveloped raster.
# landuse is CELL (integer), values 1-7:
#   1, 2      -> 1 (developed)
#   3 thru 7  -> 0 (not developed)
#   any other -> NULL
with grass.script.RegionManager():
    tools.g_region(raster="landuse")

    rules = io.StringIO(
        "1 2 = 1 developed\n"
        "3 thru 7 = 0 not developed\n"
        "* = NULL\n"
        "end\n"
    )

    tools.r_reclass(
        input="landuse",
        output="landuse_binary_dev_reclass_tmp",
        rules=rules,
        title="landuse reclassified to binary developed (temporary)",
    )

    # Convert the reclass table into a standalone raster map,
    # forced to integer (CELL) storage.
    tools.r_mapcalc(
        expression=(
            "distill_landuse_binary_dev = "
            "int(if(landuse_binary_dev_reclass_tmp == 1, 1, "
            "if(landuse_binary_dev_reclass_tmp == 0, 0, null())))"
        )
    )

    tools.g_remove(type="raster", name="landuse_binary_dev_reclass_tmp")
