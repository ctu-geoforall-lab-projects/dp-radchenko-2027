from grass.tools import Tools
tools = Tools()

tools.r_viewshed(
    input="elevation",
    output="distill_viewshed_640000_222000",
    coordinates="640000,222000",
    flags="b",
)
