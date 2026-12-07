from grass.tools import Tools
tools = Tools()

tools.r_neighbors(
    input="elevation",
    output="distill_elev_range_9x9",
    size=9,
    method="range",
    flags="c",
)
