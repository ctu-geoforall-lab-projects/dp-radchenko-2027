from grass.tools import Tools
tools = Tools()

# Inspect the geology vector map
geology_info = tools.describe_vector(map_name="geology")

# Inspect the elevation raster map
elevation_info = tools.describe_raster(map_name="elevation")

# Add a new column for area_sqm
tools.v_db_addcolumn(map="geology", columns="area_sqm double precision")

# Calculate the area in square meters and update the geology vector map
tools.v_to_db(map="geology", option="area", columns="area_sqm", unit="meters")

# Copy the geology vector map with the new area_sqm attribute to bench_geology_area
tools.g_copy(vector="geology,bench_geology_area")
