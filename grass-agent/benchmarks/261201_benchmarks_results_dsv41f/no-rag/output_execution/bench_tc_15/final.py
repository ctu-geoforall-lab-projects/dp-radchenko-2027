from grass.tools import Tools
tools = Tools()

# Copy the geology polygons to a new vector map (overwrite any leftover copy)
tools.g_copy(vector="geology,bench_geology_area", overwrite=True)

# Add the area_sqm attribute column
tools.v_db_addcolumn(
    map="bench_geology_area",
    columns="area_sqm double precision",
)

# Populate area_sqm with each polygon's area in square meters
tools.v_to_db(
    map="bench_geology_area",
    option="area",
    columns="area_sqm",
    units="meters",
    overwrite=True,
)
