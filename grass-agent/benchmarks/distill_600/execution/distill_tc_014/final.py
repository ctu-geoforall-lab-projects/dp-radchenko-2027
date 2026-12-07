from grass.tools import Tools

tools = Tools()

# Viewshed from the given viewpoint over the elevation raster.
# The -b flag produces a boolean raster: 1 = visible, 0 = not visible or NULL.
tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_638500_220500",
    coordinates="638500,220500",
    observer_elevation=2.0,
    flags="b",
)
