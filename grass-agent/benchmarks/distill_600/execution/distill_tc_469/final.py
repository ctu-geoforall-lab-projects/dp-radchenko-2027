from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="elev_points,distill_elev_points_sampled_soils")

tools.v_db_addcolumn(
    map="distill_elev_points_sampled_soils",
    columns="soil_cat integer",
)

tools.v_what_rast(
    map="distill_elev_points_sampled_soils",
    raster="soils",
    column="soil_cat",
)
