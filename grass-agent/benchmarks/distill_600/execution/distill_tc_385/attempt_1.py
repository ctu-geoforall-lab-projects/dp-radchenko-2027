from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(expression="friction_zero = 0.0")
    tools.r_walk(
        elevation="elevation",
        friction="friction_zero",
        output="distill_fire_walk_time",
        start_points="firestations",
        outdir="distill_walk_direction",
    )
    tools.r_drain(
        input="distill_fire_walk_time",
        direction="distill_walk_direction",
        output="distill_drain_path",
        drain="distill_hosp_to_fire_paths",
        start_points="hospitals",
        flags="-d",
    )
