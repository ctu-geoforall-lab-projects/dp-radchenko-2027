from grass.tools import Tools
tools = Tools()

# Compute slope and aspect from elevation
tools.r_slope_aspect(elevation="elevation", aspect="aspect_raster", format="degrees", precision="FCELL")

# Extract aspect values
aspect_raster = tools.r_extract(input="aspect_raster", where="value >= 315 AND value <= 45", output="bench_north_facing", type="FCELL")
