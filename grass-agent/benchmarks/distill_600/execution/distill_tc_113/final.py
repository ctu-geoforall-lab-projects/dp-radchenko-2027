from grass.tools import Tools

tools = Tools()

import grass.script

# Soils (10 m) and landuse (28.5 m) differ in extent and resolution, so the
# computational region is set explicitly (to the finer soils grid) and it is
# restored afterwards by the RegionManager context.
with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.r_cross(
        input=["soils", "landuse"],
        output="distill_soils_landuse_cross",
        flags="z",
    )
