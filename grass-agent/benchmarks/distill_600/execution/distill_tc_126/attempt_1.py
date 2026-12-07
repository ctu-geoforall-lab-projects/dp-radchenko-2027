from grass.tools import Tools
tools = Tools()

import grass.script

tools.v_select(
    ainput="census",
    binput="schools",
    output="distill_census_with_schools",
    operator="intersects",
    overwrite=True,
)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="distill_census_with_schools",
        raster="elevation",
        column_prefix="elev",
        method="minimum,maximum,range,average,stddev",
    )
