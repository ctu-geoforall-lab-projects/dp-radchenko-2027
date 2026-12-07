from grass.tools import Tools
tools = Tools()

# Calculate slope from elevation
tools.r_slope_aspect(elevation="elevation", slope="slope_degrees", format="degrees", overwrite=True)

# Reclassify slopes greater than 15 degrees into steep areas
import io
reclass_rules = io.StringIO("15 thru 90 = 1 steep\n* = NULL\nend")
tools.r_reclass(input="slope_degrees", output="steep_areas", rules=reclass_rules, overwrite=True)

# Convert the steep areas to vector polygons
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area", overwrite=True)

# Rename the slope raster to bench_steep_slope
tools.g_rename(raster="slope_degrees,bench_steep_slope", overwrite=True)
