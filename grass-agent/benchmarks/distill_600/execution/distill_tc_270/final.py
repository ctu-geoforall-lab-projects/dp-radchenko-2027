from grass.tools import Tools

tools = Tools()

# Both zipcodes and census are polygon (area) vector maps.
# v.overlay with operator="and" clips census areas by zipcode areas,
# writing the overlapping polygons to the output map.
tools.v_overlay(
    ainput="zipcodes",
    atype="area",
    binput="census",
    btype="area",
    operator="and",
    output="distill_zip_census_intersect",
    olayer="1,0,0",
    snap=1e-8,
    overwrite=True,
)
