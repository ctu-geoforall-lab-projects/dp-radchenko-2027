from grass.tools import Tools

tools = Tools()

tools.r_neighbors(
    input="elevation",
    output="distill_elev_median3x3",
    size=3,
    method="median",
)

tools.r_contour(
    input="distill_elev_median3x3",
    output="distill_elev_smooth_contours_15m",
    step=15,
)
