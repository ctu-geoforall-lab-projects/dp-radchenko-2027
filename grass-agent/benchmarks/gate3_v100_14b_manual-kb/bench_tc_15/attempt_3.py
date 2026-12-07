from grass.tools import Tools
tools = Tools()

# Step 1: Create a copy of the geology vector map
tools.g_copy(vector="geology", output="bench_geology")

# Step 2: Add the area_sqm column to the new vector map
tools.v_db_addcolumn(map="bench_geology", columns="area_sqm DOUBLE PRECISION")

# Step 3: Populate the area_sqm attribute with the area in square meters
tools.v_to_db(map="bench_geology", type="boundary", option="area", columns="area_sqm", units="square meters")
