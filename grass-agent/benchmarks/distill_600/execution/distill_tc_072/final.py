from grass.tools import Tools

tools = Tools()

import grass.script

# Voronoi polygons are limited by the current computational region, so the
# region is set to the extent of the points of interest. A temporary region is
# used to keep the user's original region intact.
with grass.script.RegionManager():
    tools.g_region(vector="points_of_interest")
    tools.v_voronoi(
        input="points_of_interest",
        layer="1",
        output="distill_poi_voronoi_polys",
        smoothness=0.25,
    )
