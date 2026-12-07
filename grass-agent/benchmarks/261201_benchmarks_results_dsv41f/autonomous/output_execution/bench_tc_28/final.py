from grass.tools import Tools
tools = Tools()

# Copy geology polygons to the requested output vector.
# Using overwrite=True so re-runs replace an existing map cleanly.
tools.g_copy(vector="geology,bench_geology_metrics", overwrite=True)

# Populate area (square meters). v.to.db will create the column if it does
# not exist; overwrite=True also handles the case where it already exists.
tools.v_to_db(
    map="bench_geology_metrics",
    type="centroid",
    option="area",
    columns="area_sqm",
    units="meters",
    overwrite=True,
)

# Populate perimeter (meters).
tools.v_to_db(
    map="bench_geology_metrics",
    type="centroid",
    option="perimeter",
    columns="perimeter_m",
    units="meters",
    overwrite=True,
)
