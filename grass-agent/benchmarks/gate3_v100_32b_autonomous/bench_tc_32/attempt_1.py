from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="bench_steep_slope", format="degrees", overwrite=True)

# Reclassify slopes greater than 15 degrees into steep areas
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="bench_steep_slope", res="30", flags="a")
    tools.r_mapcalc(expression="steep_areas = if(bench_steep_slope > 15, 1, null())", overwrite=True)

# Convert the steep areas to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area", overwrite=True)
