from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.g_region(res=30)
    tools.v_to_rast(
        input="census",
        type="area",
        use="cat",
        output="distill_census_cat_grid30m",
    )
