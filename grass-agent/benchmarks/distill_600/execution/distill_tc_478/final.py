from grass.tools import Tools
tools = Tools()

# Compute viewshed on the native grid of the elevation raster (no region change needed)
tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_638k_224k_3m",
    coordinates="638000,224000",
    observer_elevation=3.0,
)
