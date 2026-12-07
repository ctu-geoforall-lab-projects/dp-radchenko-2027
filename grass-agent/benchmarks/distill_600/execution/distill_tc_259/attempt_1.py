from grass.tools import Tools
import grass.script

tools = Tools()

# Work in a temporary region matching the basins raster (CELL, 10 m) so the
# original computational region is restored afterwards. landuse (28.5 m) is
# read with nearest-neighbour resampling, which is valid for categorical data.
with grass.script.RegionManager():
    tools.g_region(raster="basins")

    # Cross-tabulation of all unique category pairs (basins x landuse)
    tools.r_cross(
        input=["basins", "landuse"],
        output="distill_basins_landuse_combo",
        overwrite=True,
    )
