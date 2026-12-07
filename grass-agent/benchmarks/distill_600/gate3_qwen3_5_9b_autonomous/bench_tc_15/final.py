from grass.tools import Tools
tools = Tools()

# Step 1: Add a new column named 'area_sqm' of type DOUBLE PRECISION to vector map 'geology'
# Using v.db.addcolumn with the correct syntax for columns parameter
tools.v_db_addcolumn(map='geology', layer="1", columns="area_sqm double precision")

# Step 2: Populate the new column with area values in square meters using v.to.db
# We must pass units='square meters' as per v.to.db documentation which squares the unit when option=area
tools.v_to_db(map='geology', layer="1", type="centroid", option="area", columns="area_sqm", units="square meters")

print("Done: area_sqm column populated on bench_geology_area (output goes to 'geology')")
