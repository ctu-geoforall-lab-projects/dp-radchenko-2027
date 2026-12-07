from grass.tools import Tools

tools = Tools()

# boundary_region has no attribute table, so use layer=-1 to extract the
# centroid(s) regardless of category assignment.
tools.v_extract(
    input="boundary_region",
    type="centroid",
    layer="-1",
    output="distill_region_centroid_pts",
)
