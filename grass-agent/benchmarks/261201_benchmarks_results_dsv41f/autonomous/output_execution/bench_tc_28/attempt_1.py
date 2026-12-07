from grass.tools import Tools
tools = Tools()

# Task map is "geology"; the requested output vector is bench_geology_metrics.
# Start from a copy of the geology polygons so the original map is unchanged.
tools.g_copy(vector="geology,bench_geology_metrics", overwrite=True)

# Area and perimeter columns do not yet exist in the geology attribute table.
tools.v_db_addcolumn(
    map="bench_geology_metrics",
    columns="area_sqm double precision,perimeter_m double precision",
)

# Upload polygon area (square meters) and perimeter (meters).
tools.v_to_db(
    map="bench_geology_metrics",
    type="boundary",
    option="area",
    columns="area_sqm",
    units="meters",
)

tools.v_to_db(
    map="bench_geology_metrics",
    type="boundary",
    option="perimeter",
    columns="perimeter_m",
    units="meters",
)
