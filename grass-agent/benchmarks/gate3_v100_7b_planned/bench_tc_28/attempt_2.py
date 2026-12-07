from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons to avoid modifying the original
tools.v_export(input="geology", output="geology_copy", type="area", flags="f")

# Calculate the area and perimeter of the geology_copy polygons
tools.v_to_db(map="geology_copy", option="area", columns="area_sqm", units="meters")
tools.v_to_db(map="geology_copy", option="perimeter", columns="perimeter_m", units="meters")

# Rename the columns to match the task requirements
tools.v_db_renamecolumn(map="geology_copy", column="area_sqm", new_column="area_sqm")
tools.v_db_renamecolumn(map="geology_copy", column="perimeter_m", new_column="perimeter_m")

# Rename the layer to match the task requirements
tools.v_db_renamecolumn(map="geology_copy", column="cat", new_column="cat")

# Create the output vector map with the updated attributes
tools.v_export(input="geology_copy", output="bench_geology_metrics", type="area", flags="f")
