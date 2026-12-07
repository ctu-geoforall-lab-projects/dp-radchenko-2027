from grass.tools import Tools

tools = Tools()

# Compute the viewshed from the observer location (640500, 221000) on the
# native grid/resolution of the elevation raster. The computational region is
# already aligned with the elevation raster's native grid, so no g.region
# modification is needed.
# -b flag: boolean output (0 = not visible / NULL, 1 = visible)
tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_640500_221000",
    coordinates="640500,221000",
    observer_elevation=2.0,
    max_distance=-1,
    flags="b",
    overwrite=True,
)
