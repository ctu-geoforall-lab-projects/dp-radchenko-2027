from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope in degrees from elevation raster
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees")

# Step 2: Reclassify slopes greater than 15 degrees as steep (1) vs not steep (0)
tools.r_mapcalc(expression="bench_steep_reclass = if(bench_steep_slope > 15, 1, 0)")

# Step 3: Convert the reclassified steep-area raster to vector polygons
tools.r_to_vect(input="bench_steep_reclass", output="bench_steep", type="area")
