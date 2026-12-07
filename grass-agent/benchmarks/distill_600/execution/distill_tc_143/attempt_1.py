from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="geology")
    tools.v_to_rast(input="hospitals", type="point", use="cat", output="distill_hospitals_on_geol_rast")
    tools.r_grow_distance(
        input="distill_hospitals_on_geol_rast",
        distance="distill_hospitals_geol_dist_m",
        metric="euclidean",
        flags="m",
    )
