from grass.tools import Tools

tools = Tools()

# Work on a map copy so that the original geology map is not altered.
tools.g_copy(vector="geology,bench_geology_area")

# Populate area_sqm attribute with each polygon's area in square meters.
tools.v_to_db(
    map="bench_geology_area",
    option="area",
    columns="area_sqm",
    units="meters",
    type="boundary",  # Corrected from "area" to "boundary"
)
