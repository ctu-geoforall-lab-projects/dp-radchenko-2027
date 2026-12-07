from grass.tools import Tools

tools = Tools()

# Copy the geology polygons (vector map) to a new working copy.
# The -f flag overwrites an existing map without prompting.
tools.g_copy(vector="geology,bench_geology_area", overwrite=True)

# Add the area_sqm attribute column to hold the polygon areas in square meters.
tools.v_db_addcolumn(
    map="bench_geology_area",
    columns="area_sqm double precision",
)

# Populate the area_sqm attribute with each polygon's area (map units = meters).
tools.v_to_db(
    map="bench_geology_area",
    option="area",
    columns="area_sqm",
    units="meters",
    overwrite=True,
)
