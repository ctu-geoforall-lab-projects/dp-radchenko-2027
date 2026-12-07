from grass.tools import Tools
tools = Tools()

tools.r_neighbors(
    input="elevation",
    output="distill_elev_median_5x5",
    size=5,
    method="median",
)
