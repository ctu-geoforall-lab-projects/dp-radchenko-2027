from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope from elevation (in degrees)
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees")

# Step 2: Reclassify slopes greater than 15 degrees into steep areas (1 = steep, 0 = not steep)
tools.r_mapcalc(expression="steep_areas = if(bench_steep_slope > 15, 1, 0)")

# Step 3: Convert steep areas raster to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area", column="value")
