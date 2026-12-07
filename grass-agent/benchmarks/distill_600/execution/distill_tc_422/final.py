from grass.tools import Tools
tools = Tools()

# Select zipcode polygons (areas) that spatially overlap/contain at least one
# firestation point; matching features from map A (zipcodes) are written out.
tools.v_select(
    ainput="zipcodes",
    atype="area",
    binput="firestations",
    btype="point",
    operator="overlap",
    output="distill_zipcodes_having_firestations",
)
