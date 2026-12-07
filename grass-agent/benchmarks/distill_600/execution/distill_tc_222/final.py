from grass.tools import Tools
tools = Tools()

# Extract the region boundary lines (boundaries have no category, so use layer=-1)
tools.v_extract(
    input="boundary_region",
    type="boundary",
    layer="-1",
    output="distill_region_border_lines",
)

# Create a 200 m buffer corridor around the extracted boundary lines
tools.v_buffer(
    input="distill_region_border_lines",
    type="line",
    distance=200,
    output="distill_region_border_corridor_200m",
)
