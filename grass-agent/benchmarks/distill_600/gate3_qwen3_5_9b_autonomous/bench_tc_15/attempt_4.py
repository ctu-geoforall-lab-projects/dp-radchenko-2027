from grass.tools import Tools
tools = Tools()

# Add a new column named 'area_sqm' of type DOUBLE PRECISION to vector map 'geology'
tools.v_db_addcolumn(map='geology', layer="1", columns="area_sqm double precision")

# Populate the new column with area values in square meters using v.to.db
# The units parameter accepts 'meters' for option=area, and GRASS automatically squares it.
tools.v_to_db(map='geology', layer="1", type="centroid", option="area", columns="area_sqm", units="meters")

print("Done: area_sqm column populated on geology")
