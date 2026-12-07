from grass.tools import Tools

tools = Tools()

# Slope in degrees from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_raw_slope_deg",
    format="degrees",
)

# Floating-point map algebra: sin(slope) * elevation / 100.0
# (r.mapcalc trigonometric functions take angles in degrees)
tools.r_mapcalc(
    expression=(
        "distill_slope_elev_factor = "
        "sin(distill_raw_slope_deg) * elevation / 100.0"
    )
)
