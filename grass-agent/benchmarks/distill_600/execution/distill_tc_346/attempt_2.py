from grass.tools import Tools
tools = Tools()

import grass.script

# Use a temporary region so the user's computational region is not altered
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Generate 200 random vector points on valid (non-NULL) elevation cells.
    # r.random requires either an explicit seed or the -s flag.
    tools.r_random(
        input="elevation",
        npoints=200,
        vector="distill_elev_rand200_pts",
        seed=42,
    )

# Add the double-precision attribute column
tools.v_db_addcolumn(
    map="distill_elev_rand200_pts",
    columns="shade_val double precision",
)

# Sample the elevation_shade raster values into the new column
tools.v_what_rast(
    map="distill_elev_rand200_pts",
    raster="elevation_shade",
    column="shade_val",
)
