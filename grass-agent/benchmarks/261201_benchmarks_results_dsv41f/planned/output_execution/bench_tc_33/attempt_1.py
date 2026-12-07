from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="hospitals")
    tools.v_to_rast(
        input="hospitals",
        output="bench_hospitals_raster",
        type="point",
        use="value",
        value=1,
        overwrite=True,
    )
    tools.r_grow_distance(
        input="bench_hospitals_raster",
        distance="bench_distance",
        metric="euclidean",
        overwrite=True,
    )
