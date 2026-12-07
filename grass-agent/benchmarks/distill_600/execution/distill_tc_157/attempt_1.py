from grass.tools import Tools

tools = Tools()

# 1. Build a 100 m buffer corridor around the major roads (lines)
corridor = "distill_roadsmajor_corridor_100m"
tools.v_buffer(
    input="roadsmajor",
    output=corridor,
    type="line",
    distance=100,
)

# 2. Subtract the road corridor from the zipcode polygons
no_roads = "distill_zipcodes_no_major_roads"
tools.v_overlay(
    ainput="zipcodes",
    atype="area",
    binput=corridor,
    btype="area",
    operator="not",
    output=no_roads,
)

# 3. Compute elevation summary statistics per remaining zipcode polygon
tools.v_rast_stats(
    map=no_roads,
    raster="elevation",
    column_prefix="elev",
    method="number,minimum,maximum,range,average,stddev,variance,coeff_var,sum",
)
