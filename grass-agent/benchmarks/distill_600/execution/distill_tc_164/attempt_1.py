from grass.tools import Tools
tools = Tools()

# Clip the railroads vector lines to the boundary_region polygon extent.
# boundary_region has no attribute table (single area); railroads are lines.
tools.v_clip(
    input="railroads",
    clip="boundary_region",
    output="distill_railroads_in_region",
    overwrite=True,
)
