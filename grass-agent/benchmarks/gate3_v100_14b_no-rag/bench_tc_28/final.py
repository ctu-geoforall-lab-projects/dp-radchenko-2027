from grass.tools import Tools
tools = Tools()

# Copy the geology polygons
tools.v_copy(input="geology", output="geology_copy")

# Add area and perimeter attributes
tools.v_extramorphometrics(map="geology_copy", type="area", flags="p")

# Rename the columns to area_sqm and perimeter_m
tools.v_db_rename(table="geology_copy", column="area", new="area_sqm")
tools.v_db_rename(table="geology_copy", column="perimeter", new="perimeter_m")

# Write the updated polygons to bench_geology_metrics
tools.v_out_ogr(input="geology_copy", output="bench_geology_metrics", format="ESRI_Shapefile")
