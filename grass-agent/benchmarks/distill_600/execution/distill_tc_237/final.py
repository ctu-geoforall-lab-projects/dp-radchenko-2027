from grass.tools import Tools

tools = Tools()

# Compute the viewshed from the observer position (636000, 221000)
# across the elevation raster. The -b flag yields a boolean raster:
# 1 = visible, 0 = not visible or NULL.
tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_636k_221k",
    coordinates="636000,221000",
    flags="b",
)
