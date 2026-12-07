from grass.tools import Tools
tools = Tools()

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
        expression="bench_steep_binary = if(bench_steep_slope > 15, 1, null())"
    )

    tools.r_to_vect(
        input="bench_steep_binary",
        output="bench_steep",
        type="area",
        overwrite=True,
    )
