from grass.tools import Tools

tools = Tools()

import grass.script

with grass.script.RegionManager():
    # Match the extent and resolution of the lakes raster (10 m grid)
    tools.g_region(raster="lakes")

    # Derive aspect (degrees) from elevation on the lakes grid
    tools.r_slope_aspect(
        elevation="elevation",
        aspect="distill_lakes_grid_aspect",
        format="degrees",
        precision="FCELL",
        flags="a",
        overwrite=True,
    )

    # Resample elevation to the lakes grid using average aggregation
    tools.r_resamp_stats(
        input="elevation",
        output="distill_lakes_grid_elev_avg",
        method="average",
        overwrite=True,
    )
