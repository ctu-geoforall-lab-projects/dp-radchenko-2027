from grass.tools import Tools
tools = Tools()

# Build a binary mask of non-null water bodies
tools.r_mapcalc(expression="lake_mask_5c = if(isnull(lakes), 0, 1)")

# Expand outward by 5 cells (11x11 neighborhood = +/-5 cells) using maximum filter
tools.r_neighbors(
    input="lake_mask_5c",
    output="lake_mask_5c_buf",
    size=11,
    method="maximum",
)

# Convert the expanded mask back to a water raster with NULL outside
tools.r_mapcalc(
    expression="distill_lakes_buffered_5cells = if(lake_mask_5c_buf == 1, 1, null())"
)

# Clean up intermediate maps
tools.g_remove(type="raster", name=["lake_mask_5c", "lake_mask_5c_buf"], flags="f")
