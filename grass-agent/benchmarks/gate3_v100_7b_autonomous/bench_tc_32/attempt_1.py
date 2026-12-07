from grass.tools import Tools
tools = Tools()

# Get manual cards for required modules
slope_module_card = tools.get_manual_card("r.slope.aspect")
reclassify_module_card = tools.get_manual_card("r.recode")
v_to_rast_module_card = tools.get_manual_card("v.to.rast")
v_buffer_module_card = tools.get_manual_card("v.buffer")

# Inspect raster layers to understand data type and resolution
elevation_info = tools.describe_raster("elevation")
print(elevation_info)

# Calculate slope
tools.r_slope_aspect(elevation="elevation", slope="slope", aspect="aspect", format="degrees")

# Reclassify slopes greater than 15 degrees
reclass_rules = "slope > 15: 1, *: 0"
tools.r_recode(input="slope", output="steep_areas", rules=reclass_rules)

# Convert the reclassified areas to vector polygons
tools.v_to_rast(input="steep_areas", output="steep_areas_rast", use="cat")

# Buffer the raster areas to create vector polygons
tools.v_buffer(input="steep_areas_rast", output="bench_steep", buffer="10", type="area")
