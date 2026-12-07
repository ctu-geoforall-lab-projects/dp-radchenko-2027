from grass.tools import Tools
import grass.script

tools = Tools()

# Convert the basins raster into a smoothed polygon vector layer on its native grid.
# Intermediate region change is wrapped in a temporary region context so the
# user's original computational region is restored afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="basins")
    tools.r_to_vect(
        input="basins",
        output="distill_basins_smooth_vect",
        type="area",
        flags="s",
    )
