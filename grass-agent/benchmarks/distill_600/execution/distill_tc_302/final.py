from grass.tools import Tools
tools = Tools()

tools.r_watershed(
    elevation="elevation",
    accumulation="distill_watershed_accum",
    drainage="distill_watershed_dir",
)

tools.r_water_outlet(
    input="distill_watershed_dir",
    output="distill_outlet_basin_rast",
    coordinates="638845,220085",
)
