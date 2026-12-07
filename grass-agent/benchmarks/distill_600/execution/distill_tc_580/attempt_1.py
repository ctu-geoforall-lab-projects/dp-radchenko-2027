from grass.tools import Tools

tools = Tools()

# Clip major roads to ZIP code polygon extent using a geometric intersection.
# roadsmajor: 355 line features; zipcodes: 48 area features.
tools.v_overlay(
    ainput="roadsmajor",
    alayer="1",
    atype="line",
    binput="zipcodes",
    blayer="1",
    btype="area",
    operator="and",
    output="distill_roadsmajor_in_zipcodes",
    olayer="1,0,0",
    overwrite=True,
)
