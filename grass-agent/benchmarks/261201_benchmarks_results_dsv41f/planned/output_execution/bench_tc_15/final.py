from grass.tools import Tools
tools = Tools()

# Copy the geology polygons to a working map
tools.g_copy(vector="geology,bench_geology_area")

# Populate the area_sqm column with each polygon's area in square meters.
# For area maps the value is stored on the centroid, so type=centroid.
# (v.to.db creates the column if it does not already exist.)
tools.v_to_db(
    map="bench_geology_area",
    type="centroid",
    option="area",
    columns="area_sqm",
    units="meters",
)
