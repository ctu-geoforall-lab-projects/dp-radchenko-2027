from grass.tools import Tools
import grass.script

tools = Tools()

# Ensure the analysis runs on the native grid of the elevation raster
# without permanently altering the user's computational region.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Watershed analysis: flow accumulation + basins (threshold 2500 cells)
    tools.r_watershed(
        elevation="elevation",
        threshold=2500,
        accumulation="distill_flow_accum_2500",
        basin="distill_basins_rast_2500",
    )

# Vectorize the basins raster into smoothed area polygons
tools.r_to_vect(
    input="distill_basins_rast_2500",
    output="distill_basins_vect_2500",
    type="area",
    column="value",
    flags="s",
)
