from grass.tools import Tools
tools = Tools()

# Compute aspect from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    aspect="aspect_temp"
)

# Create bench_north_facing: 1 if aspect between 315 and 45 (north-facing), else 0
tools.r_mapcalc(
    expression="bench_north_facing = (aspect_temp >= 315 || aspect_temp <= 45) && aspect_temp != 0 ? 1 : 0"
)
