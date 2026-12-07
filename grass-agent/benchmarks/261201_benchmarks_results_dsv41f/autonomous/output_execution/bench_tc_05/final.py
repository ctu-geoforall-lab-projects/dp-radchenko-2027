from grass.tools import Tools

import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Slope in degrees from the elevation raster
    tools.r_slope_aspect(
        elevation="elevation",
        slope="bench_slope_contours",
        format="degrees",
        precision="FCELL",
        overwrite=True,
    )

    # 10-meter contour lines from the elevation raster
    tools.r_contour(
        input="elevation",
        output="bench_contours",
        step=10.0,
        cut=2,
        overwrite=True,
    )
