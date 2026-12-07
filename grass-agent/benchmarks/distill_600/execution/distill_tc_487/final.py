from grass.tools import Tools
tools = Tools()

import grass.script

tools.v_patch(
    input="schools,hospitals",
    output="distill_edu_health_points",
    overwrite=True,
)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_voronoi(
        input="distill_edu_health_points",
        layer="1",
        output="distill_edu_health_voronoi",
        overwrite=True,
    )
