from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Add area_sqm column to geology vector map
tools.v_db_addcolumn(map="geology", columns="area_sqm double precision")

# Step 2: Populate the new column with area values in meters squared using v.to.db
# Using option='area' which calculates polygon areas.
# unit=None keeps the result in square meters (default behavior for area option).
# type='centroid' ensures we are working with polygon features.
# columns specifies the name of the column to populate.
tools.v_to_db(map="geology", type="centroid", option="area", columns="area_sqm")
