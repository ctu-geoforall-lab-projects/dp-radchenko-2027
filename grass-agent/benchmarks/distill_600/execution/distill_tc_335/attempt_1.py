from grass.tools import Tools
tools = Tools()

# Polygon intersection of geology (map A) and zipcodes (map B) areas.
# Both inputs are polygonal vector maps; atype="area" is used explicitly
# for map A (v.overlay's btype only supports "area").
tools.v_overlay(
    ainput="geology",
    atype="area",
    alayer="1",
    binput="zipcodes",
    btype="area",
    blayer="1",
    operator="and",
    output="distill_geology_zipcodes_intersect",
    olayer="1,0,0",
)
