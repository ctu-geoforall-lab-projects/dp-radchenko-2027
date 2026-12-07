from grass.tools import Tools

tools = Tools()

tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_639k_223k",
    coordinates="639000,223000",
    observer_elevation=2.0,
    max_distance=3500,
    flags="b",
)
