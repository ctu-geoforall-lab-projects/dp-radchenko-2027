from grass.tools import Tools
tools = Tools()

# Convert the polygons (areas) of boundary_state into boundary line features
tools.v_to_lines(
    input="boundary_state",
    output="distill_state_boundary_lines",
    method="delaunay",
    overwrite=True,
)
