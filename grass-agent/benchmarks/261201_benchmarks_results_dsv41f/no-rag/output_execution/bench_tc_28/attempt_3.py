from grass.tools import Tools
tools = Tools()

# Copy geology polygons to the output map
tools.g_copy(vector="geology,bench_geology_metrics", overwrite=True)

# Add the two attribute columns
tools.v_db_addcolumn(
    map="bench_geology_metrics",
    columns="area_sqm double precision,perimeter_m double precision",
    overwrite=True,
)

# Populate area (square meters)
tools.v_to_db(
    map="bench_geology_metrics",
    columns="area_sqm",
    option="area",
    units="meters",
    overwrite=True,
)

# Populate perimeter (meters)
tools.v_to_db(
    map="bench_geology_metrics",
    columns="perimeter_m",
    option="perimeter",
    units="meters",
    overwrite=True,
)
