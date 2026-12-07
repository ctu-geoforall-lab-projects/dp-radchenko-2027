from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="landuse")

    tools.r_mapcalc(
        expression="distill_landuse_water_cat6 = if(landuse == 6, 1, null())"
    )

    tools.r_clump(
        input="distill_landuse_water_cat6",
        output="distill_landuse_water_clumps",
        flags="d",
    )

    tools.r_to_vect(
        input="distill_landuse_water_clumps",
        output="distill_landuse_water_polys",
        type="area",
    )
