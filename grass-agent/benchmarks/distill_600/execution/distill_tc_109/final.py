from grass.tools import Tools
tools = Tools()

# r.slope.aspect requires a true elevation surface; the current region is
# already aligned to elevation (res 10 m, N=228500, S=215000, E=645000, W=630000).
tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_elev_slope_pct",
    format="percent",
    precision="FCELL",
)
