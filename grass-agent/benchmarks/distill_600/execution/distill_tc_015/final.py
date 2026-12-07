from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="roadsmajor",
        type="line",
        use="cat",
        output="distill_roadsmajor_grid",
    )
