from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="hospitals",
        type="point",
        output="distill_hospitals_seed_cells",
        use="value",
        value=1,
    )
    tools.r_mapcalc(
        expression="distill_hospitals_seed_mask = if(distill_hospitals_seed_cells == 1, 1, null())"
    )
    tools.r_grow_distance(
        input="distill_hospitals_seed_mask",
        distance="distill_hospitals_euclid_dist",
        metric="euclidean",
        flags="m",
    )
