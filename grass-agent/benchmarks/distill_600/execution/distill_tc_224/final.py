from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_for_zonal_zip",
    format="degrees",
    overwrite=True,
)

tools.g_copy(
    vector="zipcodes,distill_zipcodes_slope_stats",
    overwrite=True,
)

tools.v_rast_stats(
    map="distill_zipcodes_slope_stats",
    raster="distill_slope_for_zonal_zip",
    column_prefix="slp",
    method="number,minimum,maximum,range,average,stddev,variance,coeff_var,sum",
)
