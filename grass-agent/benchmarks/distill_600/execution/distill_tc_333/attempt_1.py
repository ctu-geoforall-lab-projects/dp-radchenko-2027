from grass.tools import Tools

tools = Tools()

# boundary_region@PERMANENT is a single polygon area (1 boundary + 1 centroid),
# so it can be used directly as the clip map for the streets line network.
tools.v_clip(
    input="streets",
    clip="boundary_region",
    output="distill_streets_in_region",
    overwrite=True,
)
