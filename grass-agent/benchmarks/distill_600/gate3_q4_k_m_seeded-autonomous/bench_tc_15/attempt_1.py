from grass.tools import Tools

tools = Tools()

# Work on a copy of the geology polygons so that the original map is not altered.
tools.g_copy(vector="geology,bench_geology_area")

# Populate the area_sqm attribute with each polygon's area in square meters.
tools.v_to_db(
    map="bench_geology_area",
    type="area",
    option="coor",
    columns="area_sqm",
    units="meters",
    flags="c",
)
