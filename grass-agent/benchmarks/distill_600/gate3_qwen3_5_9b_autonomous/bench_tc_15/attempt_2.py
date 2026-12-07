from grass.tools import Tools
tools = Tools()

# Step 1: Add a new column named 'area_sqm' of type DOUBLE PRECISION to vector map 'geology'
# Using v.db.addcolumn with the correct syntax for columns parameter
tools.v_db_addcolumn(map='geology', layer="1", columns="area_sqm double precision")

# Step 2: Populate the new column with area values in square meters using v.to.db
# The units parameter only accepts standard GRASS units like 'meters'. When option=area is used,
# the unit value is automatically squared (e.g., meters becomes square meters).
tools.v_to_db(map='geology', layer="1", type="centroid", option="area", columns="area_sqm", units="meters")

print("Done: area_sqm column populated on geology (output goes to 'geology')")
