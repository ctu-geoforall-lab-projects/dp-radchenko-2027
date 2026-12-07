from grass.tools import Tools
tools = Tools()

# Select census polygons (areas) that spatially intersect stream lines
tools.v_select(
    ainput="census",
    atype="area",
    alayer="1",
    binput="streams",
    btype="line",
    blayer="1",
    operator="intersects",
    output="distill_census_intersecting_streams",
)
