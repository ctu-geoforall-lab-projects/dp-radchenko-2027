from grass.tools import Tools
import grass.script

tools = Tools()

# Convert the CELL basins raster into smoothed area polygons on its native grid.
# -s : smooth corners of area features
# -v : use raster values as categories (CELL raster, basins: min=2, max=30)
# values are stored in the "value" attribute column
with grass.script.RegionManager():
    tools.g_region(raster="basins")
    tools.r_to_vect(
        input="basins",
        output="distill_basins_smoothed_polys",
        type="area",
        column="value",
        flags="-sv",
        overwrite=True,
    )
