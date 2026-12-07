from grass.tools import Tools
tools = Tools()

import grass.script

tools.g_copy(vector="firestations,distill_firestations_xy_shade", overwrite=True)

tools.v_db_addcolumn(
    map="distill_firestations_xy_shade",
    columns="east_m double precision,north_m double precision",
)

tools.v_to_db(
    map="distill_firestations_xy_shade",
    type="point",
    option="coor",
    columns="east_m,north_m",
    overwrite=True,
)

with grass.script.RegionManager():
    tools.g_region(raster="elevation_shade")
    tools.v_what_rast(
        map="distill_firestations_xy_shade",
        type="point",
        raster="elevation_shade",
        column="shade_val",
    )
