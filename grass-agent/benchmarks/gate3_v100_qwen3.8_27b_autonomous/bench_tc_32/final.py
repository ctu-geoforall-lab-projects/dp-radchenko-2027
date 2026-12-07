from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope (in degrees) from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees")

# Step 2: Reclassify — keep only slopes > 15 degrees (FCELL input, so use r.mapcalc)
tools.r_mapcalc(expression="steep_areas = if(bench_steep_slope > 15, 1, null())")

# Step 3: Convert steep-areas raster to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area")
