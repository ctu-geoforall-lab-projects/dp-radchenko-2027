from grass.tools import Tools
tools = Tools()

# Step 1: Create a copy of the geology polygons
tools.v_copy(input="geology", output="geology_copy", flags="o")

# Step 2: Import the elevation raster to calculate area and perimeter
with grass.script.RegionManager():
    tools.g_region(region="elevation")

tools.r_import(input="elevation", output="elevation_rast", flags="o")

# Step 3: Convert the elevation raster to vector polygons
tools.r_to_vect(input="elevation_rast", output="elevation_poly", type="area", flags="o")

# Step 4: Calculate area and perimeter
tools.v_vect_stats(points="geology_copy", areas="elevation_poly", method="sum", area_column="area_sqm", perimeter_column="perimeter_m")

# Step 5: Move the calculated attributes back to the original geology_copy vector
tools.v_db_update(map="geology_copy", column="area_sqm", query="SELECT area_sqm FROM elevation_poly")
tools.v_db_update(map="geology_copy", column="perimeter_m", query="SELECT perimeter_m FROM elevation_poly")

# Step 6: Rename the updated vector to the desired output name
tools.v_rename(map="geology_copy", new="bench_geology_metrics")
