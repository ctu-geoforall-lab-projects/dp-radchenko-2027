from grass.tools import Tools

tools = Tools()

# Inspect the elevation raster to confirm it's a CELL integer (min=145, max=280)
# and that there are no non-NULL floating-point values.
tools.describe_raster(map_name="elevation")

# Create the binary mask: 1 where elevation <= 200, NULL elsewhere
tools.r_mapcalc(
    expression="bench_elevation_below_200 = if(elevation <= 200, 1, null())"
)
