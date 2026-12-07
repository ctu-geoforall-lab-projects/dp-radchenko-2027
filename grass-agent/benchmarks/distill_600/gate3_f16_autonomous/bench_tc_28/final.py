from grass.tools import Tools

tools = Tools()

# Copy the geology polygons (area/centroid features) to a new working map.
# v.copy fuses geometries by default, so only one copy is made.
tools.v_copy(
    input="geology",
    output="bench_geology_metrics",
    overwrite=True,
)

# Populate area_sqm and perimeter_m attributes on the copied polygons
# using the native vector attribute table column names from v.info -c.
tools.v_to_db(
    map="bench_geology_metrics",
    option="area",
    columns="area_sqm",
    units="meters",
    overwrite=True,
)
tools.v_to_db(
    map="bench_geology_metrics",
    option="perimeter",
    columns="perimeter_m",
    units="meters",
    overwrite=True,
)
