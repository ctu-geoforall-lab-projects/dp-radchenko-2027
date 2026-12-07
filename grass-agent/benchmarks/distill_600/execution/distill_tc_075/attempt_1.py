from grass.tools import Tools
import grass.script

tools = Tools()

# Ensure the computational region matches the elevation raster extent/resolution
# (temporary region, original region is restored afterwards)
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Contour lines every 15 meters across the elevation raster
    tools.r_contour(
        input="elevation",
        output="distill_elev_contours_15m",
        step=15,
        overwrite=True,
    )
