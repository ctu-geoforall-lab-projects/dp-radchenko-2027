from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        aspect="bench_aspect_ccw",
        flags="e",
        overwrite=True,
    )
    tools.r_mapcalc(
        expression="bench_aspect_compass = (90 - bench_aspect_ccw + 360) % 360"
    )
    tools.r_mapcalc(
        expression="bench_north_facing = if(bench_aspect_compass >= 315 || bench_aspect_compass <= 45, 1, 0)"
    )
