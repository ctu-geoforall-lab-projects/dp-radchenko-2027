from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.v_export(input="geology", output="geology_copy")

# Calculate the area of each polygon and store it in a new attribute column
tools.v_to_db(map="geology_copy", type="boundary", option="area", columns="area_sqm", units="square_meters")
