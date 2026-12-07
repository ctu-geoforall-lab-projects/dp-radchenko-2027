from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="census",
        type="area",
        use="attr",
        attribute_column="TOTAL_POP",
        output="distill_census_pop_grid10m",
    )
