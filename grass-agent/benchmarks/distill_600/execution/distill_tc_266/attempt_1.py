from grass.tools import Tools
tools = Tools()

# Select zipcode polygons that contain at least one school point.
# zipcodes -> areas (A), schools -> points (B), operator "contains"
# (feature B is completely inside feature A).
tools.v_select(
    ainput="zipcodes",
    atype="area",
    binput="schools",
    btype="point",
    operator="contains",
    output="distill_zipcodes_with_schools",
)
