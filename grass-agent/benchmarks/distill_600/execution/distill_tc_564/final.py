from grass.tools import Tools
import grass.script

tools = Tools()

# Convert the discrete CELL categories of "basins" into smoothed area polygons
# on the raster's native grid. Temporary region is used so the user's
# computational region is restored afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="basins")
    tools.r_to_vect(
        input="basins",
        output="distill_basins_smooth_polys",
        type="area",
        column="value",
        flags="s",
    )
