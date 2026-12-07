from grass.tools import Tools
import grass.script

tools = Tools()

# Match the computational region to the elevation raster's native grid,
# then run flow accumulation and derive the binary mask, restoring the
# original region afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Compute flow accumulation from elevation on its native grid
    tools.r_flow(
        elevation="elevation",
        flowaccumulation="distill_elev_flow_accum",
    )

    # Binary mask: 1 where flow accumulation > 500, NULL elsewhere
    tools.r_mapcalc(
        expression="distill_high_accum_500_mask = if(distill_elev_flow_accum > 500, 1, null())"
    )
