from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope from elevation (degrees)
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees")

# Step 2: Reclassify slopes > 15 degrees as steep (1), others as NULL
tools.r_mapcalc(expression="bench_steep_rast = if(bench_steep_slope > 15.0, 1, null())")

# Step 3: Convert steep areas raster to vector polygons
tools.r_to_vect(input="bench_steep_rast", output="bench_steep", type="area")
