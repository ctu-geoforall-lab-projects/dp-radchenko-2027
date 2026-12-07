from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="firestations", flags="a")
    tools.v_voronoi(
        input="firestations",
        layer="1",
        output="distill_firestations_thiessen",
        overwrite=True,
    )
