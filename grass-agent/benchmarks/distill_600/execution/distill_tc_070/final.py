from grass.tools import Tools
tools = Tools()

# Compute the minimum bounding convex hull enclosing all points in geonames
tools.v_hull(
    input="geonames",
    output="distill_geonames_convex_hull",
    flags="f",
    overwrite=True,
)
