from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="hospitals,distill_hospitals_xy_elev", overwrite=True)

tools.v_db_addcolumn(
    map="distill_hospitals_xy_elev",
    columns="x_coord double precision,y_coord double precision",
)

tools.v_to_db(
    map="distill_hospitals_xy_elev",
    type="point",
    option="coor",
    columns="x_coord,y_coord",
    overwrite=True,
)

tools.v_what_rast(
    map="distill_hospitals_xy_elev",
    type="point",
    raster="elevation",
    column="elev_val",
)
