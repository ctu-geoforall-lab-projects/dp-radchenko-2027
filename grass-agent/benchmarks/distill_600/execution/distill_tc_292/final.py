from grass.tools import Tools

tools = Tools()

# Compute boolean-mode viewshed from the observer coordinate (638000, 222000)
# using the elevation raster and a 1.75 m observer offset above the ground.
tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_638k_222k",
    coordinates="638000,222000",
    observer_elevation=1.75,
    flags="b",
    overwrite=True,
)
