from grass.tools import Tools

tools = Tools()

# Profile curvature from the elevation raster on its native grid.
# r.slope.aspect aligns the computational region to the elevation raster
# automatically (region only modified for the duration of the run).
tools.r_slope_aspect(
    elevation="elevation",
    pcurvature="distill_elev_pcurv_grid",
    overwrite=True,
)
