from grass.tools import Tools

tools = Tools()

# Flow accumulation and drainage direction from the elevation raster
tools.r_watershed(
    elevation="elevation",
    accumulation="distill_elev_accum_base",
    drainage="distill_elev_dir_base",
    overwrite=True,
)

# Delineate the watershed basin upstream of the given outlet coordinates
tools.r_water_outlet(
    input="distill_elev_dir_base",
    output="distill_outlet_watershed",
    coordinates="638300,220700",
    overwrite=True,
)
