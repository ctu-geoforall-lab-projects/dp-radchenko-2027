from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="basins")
    tools.v_to_rast(
        input="railroads",
        type="line",
        use="value",
        value=1,
        output="distill_railroads_grid",
        overwrite=True,
    )
    tools.r_grow_distance(
        input="distill_railroads_grid",
        distance="distill_railroads_dist_m",
        metric="euclidean",
        flags="m",
        overwrite=True,
    )
