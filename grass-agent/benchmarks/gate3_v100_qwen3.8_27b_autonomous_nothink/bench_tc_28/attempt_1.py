from grass.tools import Tools

tools = Tools()

# 1. Copy the geology vector map to bench_geology_metrics
tools.g_copy(vector="geology,bench_geology_metrics", overwrite=True)

# 2. Add area_sqm and perimeter_m columns to the attribute table
tools.v_db_addcolumn(
    map="bench_geology_metrics",
    layer="1",
    columns="area_sqm double precision, perimeter_m double precision"
)

# 3. Populate area_sqm with area in square meters
tools.v_to_db(
    map="bench_geology_metrics",
    layer="1",
    type="centroid",
    option="area",
    columns="area_sqm",
    units="meters",
    overwrite=True
)

# 4. Populate perimeter_m with perimeter in meters
tools.v_to_db(
    map="bench_geology_metrics",
    layer="1",
    type="centroid",
    option="perimeter",
    columns="perimeter_m",
    units="meters",
    overwrite=True
)
