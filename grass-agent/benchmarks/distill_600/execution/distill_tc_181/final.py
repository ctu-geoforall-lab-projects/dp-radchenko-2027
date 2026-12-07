from grass.tools import Tools
tools = Tools()

# Derive slope in degrees from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_mask",
    format="degrees",
    precision="FCELL",
    overwrite=True,
)

# Floating-point masked terrain index: only cells with elevation > 110 m
# AND slope > 5 degrees keep the sine-weighted value, all others become NULL.
# Note: r.mapcalc's sin() expects degrees, matching the slope map above.
tools.r_mapcalc(
    expression=(
        "distill_high_steep_sine_index = "
        "if(elevation > 110 && distill_slope_deg_for_mask > 5, "
        "(elevation * sin(distill_slope_deg_for_mask)) / 100.0, null())"
    ),
    overwrite=True,
)
