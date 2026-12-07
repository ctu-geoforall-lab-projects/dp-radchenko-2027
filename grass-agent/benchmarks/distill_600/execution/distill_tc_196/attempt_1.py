from grass.tools import Tools

tools = Tools()

# Slope in degrees (float) from the elevation DEM
tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_ratio",
    format="degrees",
    precision="FCELL",
    overwrite=True,
)

# Floating-point ratio: 2 * slope / (elevation + 10)
tools.r_mapcalc(
    expression="distill_slope_elev_ratio_float = double(distill_slope_deg_for_ratio) / (double(elevation) + 10.0)",
    overwrite=True,
)
