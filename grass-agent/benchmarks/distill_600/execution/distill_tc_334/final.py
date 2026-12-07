from grass.tools import Tools

tools = Tools()

# Select census polygons which spatially intersect major roads lines.
# census polygons are treated as "area" features of vector map A,
# roadsmajor lines as "line" features of vector map B.
tools.v_select(
    ainput="census",
    atype="area",
    binput="roadsmajor",
    btype="line",
    operator="intersects",
    output="distill_census_with_major_roads",
    overwrite=True,
)
