from grass.tools import Tools
tools = Tools()

import io
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    tools.r_slope_aspect(
        elevation="elevation",
        slope="bench_steep_slope",
        format="degrees",
        overwrite=True,
    )

    tools.r_mapcalc(
        expression="bench_steep_binary = if(bench_steep_slope > 15, 1, 0)"
    )

    rules = io.StringIO("1 = 1\n")
    tools.r_reclass(
        input="bench_steep_binary",
        output="bench_steep_reclass",
        rules=rules,
        title="Steep areas (slope > 15 degrees)",
        overwrite=True,
    )

    tools.r_to_ve
