from grass.tools import Tools
import grass.script

tools = Tools()

tools.v_buffer(
    input="railroads",
    type="line",
    distance=75,
    output="distill_railroads_buf_75m",
)

tools.v_overlay(
    ainput="census",
    atype="area",
    binput="distill_railroads_buf_75m",
    btype="area",
    operator="not",
    output="distill_census_minus_rail",
)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="distill_census_minus_rail",
        type="area",
        raster="elevation",
        column_prefix="elev",
        method="number,null_cells,minimum,maximum,range,average,stddev,variance,coeff_var,sum,first_quartile,median,third_quartile,percentile",
        percentile=90,
    )
