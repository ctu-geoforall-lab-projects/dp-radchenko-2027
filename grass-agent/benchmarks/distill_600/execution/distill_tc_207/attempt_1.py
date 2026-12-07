from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="census,distill_census_shade_zonal_poly")
tools.v_rast_stats(
    map="distill_census_shade_zonal_poly",
    raster="elevation_shade",
    column_prefix="shd",
    type="area",
)
