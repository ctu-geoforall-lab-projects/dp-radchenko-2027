from grass.tools import Tools
import grass.script

tools = Tools()

# Voronoi tessellation bounds are limited by the current computational region,
# so temporarily set the region to cover the hospitals point map.
with grass.script.RegionManager():
    tools.g_region(vector="hospitals")
    tools.v_voronoi(
        input="hospitals",
        output="distill_hospitals_voronoi_cells",
        layer="1",
        overwrite=True,
    )
