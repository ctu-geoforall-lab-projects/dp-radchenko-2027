from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_mask_calc",
    format="degrees",
    overwrite=True,
)

tools.r_mapcalc(
    expression=(
        "distill_elev_slope_sine_masked_float = "
        "if(elevation > 90 && distill_slope_deg_for_mask_calc >= 3, "
        "(double(elevation) * sin(distill_slope_deg_for_mask_calc)) / 100.0, "
        "null())"
    ),
    overwrite=True,
)
