from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to a new map
tools.g_copy(vector="geology,bench_geology_area")

# Populate the area_sqm column with each polygon's area in square meters
# (units="meters" yields square meters for option=area per the manual notes)
tools.v_to_db(
    map="bench_geology_area",
    option="area",
    columns="area_sqm",
    type="centroid",
    units="meters",
    layer="1"
)
