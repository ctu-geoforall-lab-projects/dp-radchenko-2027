from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to a new map in the current mapset
tools.g_copy(vector="geology,bench_geology_metrics")

# Add the target columns to the attribute table
tools.v_db_addcolumn(map="bench_geology_metrics", columns="area_sqm double precision,perimeter_m double precision")

# Populate area (in square meters) from centroid feature type
tools.v_to_db(map="bench_geology_metrics", option="area", columns="area_sqm", type="centroid", units="meters", overwrite="1")

# Populate perimeter (in meters) from boundary feature type
tools.v_to_db(map="bench_geology_metrics", option="perimeter", columns="perimeter_m", type="boundary", units="meters", overwrite="1")
