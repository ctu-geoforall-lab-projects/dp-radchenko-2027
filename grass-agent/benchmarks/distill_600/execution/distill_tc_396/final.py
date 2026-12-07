from grass.tools import Tools
import grass.script

tools = Tools()

# Ensure processing on the soils raster's native grid/extent,
# then restore the original computational region afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="soils")

    # Clump contiguous cells of identical soil category, including
    # diagonal neighbors (-d), into uniquely numbered patches.
    tools.r_clump(
        input="soils",
        output="distill_soils_clumped_diag",
        flags="d",
    )
