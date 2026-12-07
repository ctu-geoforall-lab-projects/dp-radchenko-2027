from grass.tools import Tools

tools = Tools()

tools.r_contour(
    input="elevation",
    output="distill_elev_contours_10m",
    step=10,
)
