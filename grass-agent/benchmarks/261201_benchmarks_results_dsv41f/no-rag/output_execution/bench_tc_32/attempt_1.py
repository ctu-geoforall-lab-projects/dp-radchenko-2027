from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope")

# Reclassify slopes greater than 15 degrees as steep areas
tools.r_mapcalc(expression="bench_steep_areas = if(bench_steep_slope > 15, 1, null())")

# Convert steep areas to vector polygons
tools.r_to_vect(input="bench_steep_areas", output="bench_steep", type="area")
