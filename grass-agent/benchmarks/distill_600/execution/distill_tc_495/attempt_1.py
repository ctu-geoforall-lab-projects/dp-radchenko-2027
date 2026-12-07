from grass.tools import Tools
import grass.script

tools = Tools()

# Use the native grid (extent and resolution) of the elevation raster,
# with a temporary region so the user's region is restored afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Rasterize the geology polygon areas using their category values.
    tools.v_to_rast(
        input="geology",
        type="area",
        use="cat",
        output="distill_geology_cat_grid",
        overwrite=True,
    )
