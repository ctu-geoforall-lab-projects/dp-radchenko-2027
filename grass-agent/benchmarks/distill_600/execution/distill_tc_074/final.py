from grass.tools import Tools
tools = Tools()

tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_635000_225000",
    coordinates="635000,225000",
    observer_elevation=2,
    flags="b",
)
