from grass.tools import Tools
tools = Tools()

import grass.script

# Work on the soils raster's native grid without permanently altering
# the user's computational region.
with grass.script.RegionManager():
    tools.g_region(raster="soils")

    # Cardinal (4-neighbor) clumping only: do NOT use the -d flag.
    tools.r_clump(
        input="soils",
        output="distill_soils_cardinal_clumps",
        title="Contiguous cardinal clumps of soils categories",
    )
