from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_mapcalc(
        expression="distill_forest_only_rast = if(landuse == 5, 1, null())",
        overwrite=True,
    )
    tools.r_clump(
        input="distill_forest_only_rast",
        output="distill_forest_clumps_ortho",
        overwrite=True,
    )
    tools.r_to_vect(
        input="distill_forest_clumps_ortho",
        output="distill_forest_patch_polys",
        type="area",
        overwrite=True,
    )
