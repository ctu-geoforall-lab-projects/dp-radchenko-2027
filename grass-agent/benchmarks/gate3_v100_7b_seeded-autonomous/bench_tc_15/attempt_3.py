from grass.tools import Tools
tools = Tools()

# Create a copy of the geology vector map
tools.v_copy(input="geology", output="geology_copy")

# Populate the area_sqm attribute with each polygon's area in square meters
tools.v_to_db(map="geology_copy", option="area", columns="area_sqm", units="square_meters")
