from grass.tools import Tools
import grass.script

tools = Tools()

# Work on the native grid of the landuse raster; original region is restored afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="landuse")

    # Cross-tabulate geology categories with landuse categories.
    tools.r_cross(
        input=["geology", "landuse"],
        output="distill_geol_landuse_cross",
        flags="z",
        overwrite=True,
    )
