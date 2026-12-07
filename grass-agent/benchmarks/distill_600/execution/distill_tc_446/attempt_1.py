from grass.tools import Tools

tools = Tools()

# Extract the polygon boundary of boundary_region as vector lines.
# The map has no attribute table, so use layer=-1 to select boundaries
# without category requirements.
tools.v_extract(
    input="boundary_region",
    layer="-1",
    type="boundary",
    output="distill_region_bndry_lines",
)

# Buffer the boundary lines by 100 m to create a border corridor polygon.
tools.v_buffer(
    input="distill_region_bndry_lines",
    output="distill_region_bndry_buf100m",
    type="line",
    distance=100,
)
