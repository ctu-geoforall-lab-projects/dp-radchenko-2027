from grass.tools import Tools

tools = Tools()

# Intersect geology polygons (A) with zipcode polygons (B)
tools.v_overlay(
    ainput="geology",
    atype="area",
    binput="zipcodes",
    btype="area",
    operator="and",
    output="distill_geol_zipcode_intersection",
    overwrite=True,
)
