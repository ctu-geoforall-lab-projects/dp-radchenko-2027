from grass.tools import Tools
tools = Tools()

tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_637500_223500",
    coordinates="637500,223500",
    observer_elevation=2.0,
    target_elevation=0.0,
    flags="b",
)
