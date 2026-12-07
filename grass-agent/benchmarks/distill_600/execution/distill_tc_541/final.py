from grass.tools import Tools

tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_pct_grid",
    aspect="distill_aspect_deg_grid",
    format="percent",
    precision="FCELL",
)
