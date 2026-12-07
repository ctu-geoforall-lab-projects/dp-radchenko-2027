from grass.tools import Tools
tools = Tools()

# Aspect in degrees counter-clockwise from East (flat = 0), computed on the
# native grid/resolution of the elevation raster (r.slope.aspect aligns the
# computational region to the input DEM by default, without -a).
tools.r_slope_aspect(
    elevation="elevation",
    aspect="distill_elev_aspect_ccw_deg",
    format="degrees",
    precision="FCELL",
    flags="n",
)
