from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="basins")

    tools.r_to_vect(
        input="basins",
        output="distill_basins_raw_polys",
        type="area",
    )

    tools.v_to_lines(
        input="distill_basins_raw_polys",
        output="distill_basins_boundary_lines",
    )
